import sqlite3

def complete_task(task_id):
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN DEFAULT FALSE
            )
        ''')
        cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (1,'изучить SQLite',FALSE)")
        cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (2,'Сделать покупки',FALSE")

def complete_task(task_id):
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute(
            "UPDATE tasks SET completed = TRUE WHERE id = ?",
            (task_id,)
        )
        print(f"ок Задача {task_id} выполнена!")
complete_task(2)