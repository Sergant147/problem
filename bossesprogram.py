from typing import Optional, List
import databases
from sqlmodel import SQLModel, Field, create_engine, select, Session, Relationship
from fastapi import FastAPI, Depends
import uvicorn

class Teacher(SQLModel, table=True, extend_existing=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=50)
    description: str = Field(max_length=100000)
    lessons: List["Lesson"] = Relationship(back_populates="teacher")

class Student(SQLModel, table=True, extend_existing=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=50)
    email: str = Field(max_length=50)
    age: int
    calendar: Optional["Calendar"] = Relationship(back_populates="student")
    lessons: List["Lesson"] = Relationship(back_populates="student")

class Calendar(SQLModel, table=True, extend_existing=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    student_id: int = Field(foreign_key="student.id")
    student: Student = Relationship(back_populates="calendar")
    lesson_ids: str = Field(default="[]")

class Lesson(SQLModel, table=True, extend_existing=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    status: str = Field(max_length=50)
    student_id: int = Field(foreign_key="student.id")
    teacher_id: int = Field(foreign_key="teacher.id")
    student: Student = Relationship(back_populates="lessons")
    teacher: Teacher = Relationship(back_populates="lessons")

DATABASE_URL = "sqlite:///safasdormother.db"
engine = create_engine(url=DATABASE_URL)
metadata = SQLModel.metadata.create_all(bind=engine)

def get_db():
    try:
        with Session(bind=engine) as session:
            yield session
    except Exception as e:
        print(e)
        yield None

app = FastAPI()

@app.get("/")
async def root(db=Depends(get_db)):
    if db is None:
        return {"message": "Error while connecting to the database."}

    with db as session:
        pass

    return {"message": "Hello"}
uvicorn.run('main:app')