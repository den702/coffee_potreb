import sqlite3
with sqlite3.connect('tasks.db') as connection:
    cursor = connection.cursor()
    cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed BOOLEAN DEFAULT FALSE)
            ''')
def add_task(title):
    with sqlite3.connect('tasks.db') as connection:
        cursor=connection.cursor()
        cursor.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )
        print(f"задача '{title}' добавлена")
#ДОБАВЛЕНИЕ ЗАДАЧИ

add_task("Изучить SQLITE")
add_task("Сделать покупки")