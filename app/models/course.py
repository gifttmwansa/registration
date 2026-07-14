from database import get_connection

def create_table():  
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
    