from sqlalchemy import create_engine,MetaData,Table,Column,Integer,String,Boolean,insert,select,update,delete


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

with engine.connect() as connection:
    insert_query=insert(tasks_table).values([
        {'title':'изучить sql alchemy core','completed':False},
        {'title': 'написать приложение', 'completed': False},
        {'title': 'протестировать код', 'completed': False}
    ])
    result=connection.execute(insert_query)
    connection.commit()
    print(f"CREATE: Добавлено {result.rowcount} задач")
