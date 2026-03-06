import sqlite3

with sqlite3.connect('tasks.db') as connection:
    cursor=connection.cursor()
    #cursor.execute('''
    #    CREATE TABLE IF NOT EXISTS tasks(
    #    id INTEGER PRIMARY KEY AUTOINCREMENT,
    #    title TEXT NOT NULL,
    #    completed BOOLEAN DEFAULT FALSE)
    #    ''')
    #cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (1,'изучить SQLite',0)")
    #cursor.execute("INSERT OR IGNORE INTO tasks (id,title,completed) VALUES (2,'Сделать покупки',0)")
def delete_task(task_id):
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?",(task_id,))
        print(f"Задача {task_id} удалена")
delete_task()