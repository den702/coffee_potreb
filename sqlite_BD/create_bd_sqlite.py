import sqlite3
connection=sqlite3.connect('tasks.db')
cursor=connection.cursor()
print("БД создана")
connection.close()