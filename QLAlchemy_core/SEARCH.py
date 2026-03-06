from sqlalchemy import String
from sqlalchemy import ForeignKey, Column, Integer, Boolean
from sqlalchemy.orm import relationship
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

#ПОЛЬЗОВАТЕЛЬ (один) -> ЗАДАЧИ (много)
class User(Base):
    __tablename__='users'

    id=Column(Integer, primary_key=True)
    name=Column(String,nullable=False)
    # СВЯЗЬ С ЗАДАЧАМИ
    tasks=relationship("UserTask")

#ЗАДАЧА ПРИНАДЛЕЖИТ ПОЛЬЗОВАТЕЛЮ
class UserTask(Base):
    __tablename__='user_tasks'

    id=Column(Integer, primary_key=True)
    title=Column(String,nullable=False)
    user_id=Column(Integer,ForeignKey('users.id'))

#СОЗДАЕМ ТАБЛИЦЫ И ДАННЫЕ
Base.metadata.create_all(engine)
session=Session(bind=engine)
user=User(name="Анна")
#ДЛЯ ПОИСКА ЗАДАЧИ ПО КЛЮЧЕВОМУ СЛОВУ
with Session(engine) as session:
    print("\n--- Поиск задач со словом 'Python' ---")

    # .filter(UserTask.title.like('%Python%')) — это аналог SQL: WHERE title LIKE '%Python%'
    python_tasks = session.query(UserTask).filter(UserTask.title.like(f'%{input()}%')).all()

    if python_tasks:
        for task in python_tasks:
            # Благодаря связи relationship, мы можем сразу узнать имя владельца!
            print(f"Найдена задача: {task.title} Владелец: {user.name})")
    else:
        print("Задач с таким словом не найдено.")
session.close()