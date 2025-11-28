from fastapi import FastAPI
from sqlmodel import Session, select
from database import Student, engine, create_db

app = FastAPI()
create_db()  # create tables


# create student
@app.post("/students")
def create_student(student: Student):
    with Session(engine) as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student

#Read All
@app.get("/students")
def all_students():
    with Session(engine) as session:
        result = session.exec(select(Student)).all()
        return result

#Read One Student
@app.get("/students/{id}")
def get_student(id: int):
    with Session(engine) as session:
        student = session.get(Student,student_id)
        return student or {"error": "Student not found"}

# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with Session(engine) as session:
        student = session.get(Student,student_id)
        if not student:
            return {"error": "Student not found"}
        session.delete(student)
        session.commit()
        return {"message": "Deleted successfully"}
