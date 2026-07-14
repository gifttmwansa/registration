from database import get_connection

def create_table():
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