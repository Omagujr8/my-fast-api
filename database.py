from sqlmodel import SQLModel, Field, create_engine

DATABASE_URL = "sqlite:///students.db"
engine = create_engine(DATABASE_URL, echo=True)

class Student(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    age: int

def create_db():
    SQLModel.metadata.create_all(engine)