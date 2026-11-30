import psycopg
from psycopg.rows import dict_row

password = input("Enter your database password: ")

def get_all_tasks():
    with psycopg.connect(
        dbname="taskflow",
        user="postgres",
        password=password,
        host="localhost",
        port=5432,
        row_factory=dict_row,
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tasks;")
            return cur.fetchall()

def get_tasks_via_function():
    with psycopg.connect(
        dbname="taskflow",
        user="postgres",
        password=password,
        host="localhost",
        port=5432,
        row_factory=dict_row,
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM get_tasks();")
            return cur.fetchall()

def add_task(title):
    with psycopg.connect(
        dbname="taskflow",
        user="postgres",
        password=password,
        host="localhost",
        port=5432,
        row_factory=dict_row,
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO tasks (title) VALUES (%s);", (title,)
            )
            
add_task("Learn React")

#tasks = get_all_tasks()
tasks = get_tasks_via_function()

for task in tasks:
    print(f"Task {task['id']}: {task['title']} ({task['status']})")