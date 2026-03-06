from sqlalchemy import create_engine,MetaData,Table,Column,Integer,String,Boolean,insert,select,update,delete

from Alchemy_core_READ import result

engine=create_engine('sqlite:///tasks.db')
metadata=MetaData()

tasks_table=Table(
    'tasks',metadata,
    Column('id',Integer,primary_key=True),
    Column('title',String,nullable=False),
    Column('completed',Boolean,default=False)
)
with engine.connect() as connection:
    delete_query=delete(tasks_table).where(tasks_table.c.id==6)
    result=connection.execute(delete_query)
    connection.commit()
    print(f"\n DELETE: Удалено {result.rowcount} задач")