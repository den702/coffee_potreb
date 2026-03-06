import sqlite3
def add_task(title):
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (1,'изучить SQLite',0)")
        cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (2,'Сделать покупки',0)")
def get_all_tasks():
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM tasks")
        return cursor.fetchall()

def show_tasks():
    tasks=get_all_tasks()
    print("список задач:")
    for task in tasks:
        status = "ок" if task[2] else "wait"
        print(f"{status}{task[1]}")

show_tasks()
