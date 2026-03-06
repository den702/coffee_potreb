from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()
engine=create_engine('sqlite:///orm_tasks.db')

class Task(Base):
    __tablename__ = 'tasks'

    id=Column(Integer,primary_key=True)
    title= Column(String,nullable=False)
    completed= Column(Boolean, default=False)

    def __repr__(self):
        status="ok" if self.completed else "wait"
        return f"<Task:{status} {self.title}>"
print("Модель Task создана")