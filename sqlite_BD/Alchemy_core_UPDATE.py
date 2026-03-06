from sqlalchemy import create_engine,MetaData,Table,Column,Integer,String,Boolean,insert,select,update,delete
engine=create_engine('sqlite:///tasks.db')
metadata=MetaData()

tasks_table=Table(
    'tasks',metadata,
    Column('id',Integer,primary_key=True),
    Column('title',String,nullable=False),
    Column('completed',Boolean,default=False)
)
with engine.connect() as connection:
    #ОТМЕЧАЕМ ПЕРВУЮ ЗАДАЧУ КАК ВЫПОЛНЕННУЮ
    update_query=update(tasks_table).where(tasks_table.c.id==1).values(completed=True)

    result=connection.execute(update_query)
    connection.commit()
    print(f"\n UPDATE: Обновлено {result.rowcount} задач")
