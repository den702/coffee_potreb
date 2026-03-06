from asyncio import all_tasks
from os import add_dll_directory
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, Session
from sqlalchemy.orm import sessionmaker

Base = declarative_base()
engine=create_engine('sqlite:///orm_tasks.db')

#Модель=Python-класс=таблица в БД
class Task(Base):
    __tablename__ = 'tasks'

# Поля таблицы как атрибуты файла
    id=Column(Integer,primary_key=True)
    title= Column(String,nullable=False)
    completed= Column(Boolean, default=False)
# Красивое отображение обьекта
    def __repr__(self):
        status="ok" if self.completed else "wait"
        return f"Task:{status} {self.title}"

# Создаем таблицу в БД
Base.metadata.create_all(engine)

# Создаем сессиию для работы с данными
Session=sessionmaker(bind=engine)
session=Session()

all_tasks=session.query(Task).all()
print("READ: Все задачи:")
for task in all_tasks:
    print(f" {task}")

#ПОЛУЧИТЬ КОНКРЕТНУЮ ЗАДАЧУ ПО ID
task=session.get(Task,1)
print(f"Задача с ИД=1 {task}")