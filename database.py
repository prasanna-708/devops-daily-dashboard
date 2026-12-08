
import sqlite3
import os

# Database file name
DB_NAME = os.getenv("DB_PATH", "tasks.db")


# Create database table
def create_table():

    # Create database directory if it does not exist
    os.makedirs(os.path.dirname(DB_NAME) or ".", exist_ok=True)

    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            category TEXT NOT NULL,
            status TEXT NOT NULL,
            hours REAL DEFAULT 0,
            task_date TEXT NOT NULL,
            description TEXT
        )
    """)

    connection.commit()
    connection.close()


# Add a new task
def add_task(task_name, category, status, hours, task_date, description):

    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        INSERT INTO tasks
        (task_name, category, status, hours, task_date, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (task_name, category, status, hours, task_date, description))

    connection.commit()
    connection.close()


# Retrieve all tasks
def get_tasks():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.execute(
        "SELECT * FROM tasks ORDER BY task_date DESC, id DESC"
    )

    tasks = cursor.fetchall()

    connection.close()

    return tasks
