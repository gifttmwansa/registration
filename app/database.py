import sqlite3
from contextlib import contextmanager
sqlite_file_name = "school.db"

@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def create_table():
    with get_connection() as connection:
        connection.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            email TEXT NOT NULL,
            country TEXT NOT NULL,
            id_number INTEGER NOT NULL
            )''')

    with get_connection() as connection:
        connection.execute('''
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            subject TEXT,
            email TEXT,
            experience_years INTEGER,
            employee_id INTEGER
        )
        ''')
    
    with get_connection() as connection:
        connection.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            code TEXT,
            credits INTEGER,
            department TEXT,
            max_students INTEGER
        )''')
    

def add_student(name, age, animal, country, id_number):
    connection = get_connection()
    connection.execute("INSERT INTO students (name, age, animal, country, id_number) VALUES (?, ?, ?, ?, ?)",
                 (name, age, animal, country, id_number))
    connection.commit()
    connection.close()

def get_student():
    connection = get_connection()
    students = connection.execute("SELECT * FROM students").fetchall()
    connection.close()
    return [dict(row) for row in students]

def add_teacher(name, subject, email, experience_years, employee_id):
    connection = get_db_connection()
    connection.execute("INSERT INTO teachers (name, subject, email, experience_years, employee_id) VALUES (?, ?, ?, ?, ?)",
                 (name, subject, email, experience_years, employee_id))
    connection.commit()
    connection.close()

def get_teachers():
    connection = get_connection()
    teachers = connection.execute("SELECT * FROM teachers").fetchall()
    connection.close()
    return [dict(row) for row in teachers]

def update_teacher(teacher_id, name, subject, email, experience_years, employee_id):
    connection = get_connection()
    connection.execute('''
        UPDATE teachers SET name=?, subject=?, email=?, experience_years=?, employee_id=? WHERE id=?
    ''', (name, subject, email, experience_years, employee_id, teacher_id))
    connection.commit()
    connection.close()

def delete_teacher(teacher_id):
    connection = get_connection()
    connection.execute("DELETE FROM teachers WHERE id=?", (teacher_id,))
    connection.commit()
    connection.close()

def add_course(title, code, credits, department, max_students):
    connection = get_connection()
    connection.execute("INSERT INTO courses (title, code, credits, department, max_students) VALUES (?, ?, ?, ?, ?)",
                 (title, code, credits, department, max_students))
    connection.commit()
    connection.close()

def get_courses():
    connection = get_connection()
    courses = connection.execute("SELECT * FROM courses").fetchall()
    connection.close()
    return [dict(row) for row in courses]

def update_course(course_id, title, code, credits, department, max_students):
    connection = get_connection()
    connection.execute('''
        UPDATE courses SET title=?, code=?, credits=?, department=?, max_students=? WHERE id=?
    ''', (title, code, credits, department, max_students, course_id))
    connection.commit()
    connection.close()

def delete_course(course_id):
    connection = get_connection()
    connection.execute("DELETE FROM courses WHERE id=?", (course_id,))
    connection.commit()
    connection.close()
