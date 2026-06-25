from fastapi import FastAPI
from pydantic import BaseModel
from database import create_table, add_student, get_students

app = FastAPI()
create_table()

class Student(BaseModel):
    name: str
    age: int
    animal: str
    country: str
    id_number: int

class Teacher(BaseModel):
    name: str
    subject: str
    email: str
    experience_years: int
    employee_id: int

class Course(BaseModel):
    title: str
    code: str
    credits: int
    department: str
    max_students: int


@app.get("/")
def home():
    return {"message": "Welcome to the School API Server"}

@app.get("/students")
def list_students():
    return get_student()

@app.post("/students") 
def register_student(student: Student):
    add_student(
        student.name, 
        student.age, 
        student.animal, 
        student.country, 
        student.id_number)
    return {"message": "Student registered successfully"}        

@app.post("/teachers")
def register_teacher(teacher: Teacher):
    add_teacher(
        teacher.name, 
        teacher.subject, 
        teacher.email, 
        teacher.experience_years, 
        teacher.employee_id)
    return {"message": "Teacher registered successfully"}

@app.get("/teachers")
def list_teachers():
    return get_teachers()

@app.put("/teachers/{teacher_id}")
def add_teacher(teacher_id: int, teacher: Teacher):
    update_teacher(
        teacher_id, 
        teacher.name, 
        teacher.subject, 
        teacher.email, 
        teacher.experience_years, 
        teacher.employee_id)
    return {"message": "Teacher updated successfully"}

@app.delete("/teachers/{teacher_id}")
def remove_teacher(teacher_id: int):
    delete_teacher(teacher_id)
    return {"message": "Teacher deleted successfully"}


@app.post("/courses")
def register_course(course: Course):
    database.add_course(course.title, 
    course.code, 
    course.credits, 
    course.department, 
    course.max_students)
    return {"message": "Course created successfully"}

@app.get("/courses")
def list_courses():
    return get_courses()

@app.put("/courses/{course_id}")
def edit_course(course_id: int, course: Course):
    update_course(
        course_id, 
        course.title,
        course.code, 
        course.credits, 
        course.department, 
        course.max_students)
    return {"message": "Course updated successfully"}

@app.delete("/courses/{course_id}")
def remove_course(course_id: int):
    delete_course(course_id)
    return {"message": "Course deleted successfully"}
