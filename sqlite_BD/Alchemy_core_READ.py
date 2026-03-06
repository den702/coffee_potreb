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
    select_query = select(tasks_table)
    result = connection.execute(select_query)
    tasks = result.fetchall()

print("\n READ: список всех задач:")
for task in tasks:
    status = "ok" if task.completed else "wait"
    print(f"{task.id}. {status} {task.title}")
