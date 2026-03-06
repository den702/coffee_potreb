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
task1=UserTask(title="Изучить Python",user_id=1)
task2=UserTask(title="Написать код",user_id=1)

session.add_all([user,task1,task2])
session.commit()

#ПОЛУЧАЕМ СВЯЗАННЫЕ ОБЬЕКТЫ
print(f"Пользователь: {user.name}")
print(f"Задач:{len(user.tasks)}")
for task in user.tasks:
    print(f"- {task.title}")

