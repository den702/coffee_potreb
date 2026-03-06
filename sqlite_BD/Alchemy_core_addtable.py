from sqlalchemy import create_engine,MetaData,Table,Column,Integer,String,Boolean
from sqlalchemy.testing.suite.test_reflection import metadata

engine=create_engine('sqlite:///tasks.db')
metadata=MetaData()

tasks_table=Table(
    'tasks',
    metadata,
    Column('id',Integer,primary_key=True),
    Column('title',String,nullable=False),
    Column('completed',Boolean,default=False)
)

metadata.create_all(engine)
print("ОК Таблица создана")