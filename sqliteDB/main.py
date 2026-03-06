from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from  typing import  Annotated
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

app=FastAPI() #Создание приложения

engine=create_async_engine('sqlite+aiosqlite:///books.db') #Подключение к базе данных

new_session=async_sessionmaker(engine,expire_on_commit=False) #Создаётся фабрика сессий

async def get_session(): #создаёт сессию,передаёт её в endpoint,автоматически закрывает после выполнения
    async with new_session() as session:
        yield session

SessionDep=Annotated[AsyncSession,Depends(get_session)] #Это сокращённая запись зависимости.

class Base(DeclarativeBase):
    pass

class BookModel(Base): #Создание базового класса модели
    __tablename__ = "books" #Таблица будет называться books

    id: Mapped[int] = mapped_column(primary_key=True) #Модель таблицы Book
    title: Mapped[str]
    author: Mapped[str]

@app.post("/setup_database") #Endpoint для создания таблиц
async def setup_database(): #Создаём POST-метод /setup_database.
    async with engine.begin() as conn:#Открываем подключение к БД.
        await conn.run_sync(Base.metadata.drop_all) #Удаляем все таблицы.
        await conn.run_sync(Base.metadata.create_all) #Создаём таблицы заново.
    return {"ok": True}

class BookAddSchema(BaseModel):#Схема для добавления книги
    title: str
    author: str

class BookSchema(BookAddSchema):#Наследуется от BookAddSchema, добавляется id.
    id: int

class BookDeleteSchema(BaseModel):
    id: int

class BookUpdateSchema(BaseModel):
    title: str
    author: str
@app.post("/books") #Добавление книги
async def add_book(data: BookAddSchema,session:SessionDep):#data — тело запроса,session — автоматически передаётся через Depends
    new_book=BookModel( #Создаётся объект книги.
        title=data.title,
        author=data.author
    )
    session.add(new_book)# Добавляем в сессию
    await session.commit() #Сохраняем в базу.
    return {"ok":True}

@app.delete("/books")
async def delete_book(data: BookDeleteSchema, session: SessionDep):
    book = await session.get(BookModel, data.id)
    if not book:
        return {"error": "Book not found"}
    await session.delete(book)
    await session.commit()
    return {"ok": True}

@app.get("/books") #Получение всех книг
async def get_books(session: SessionDep):#создаем GET endpoint.
    query = select(BookModel) #Создаём SQL-запрос
    result=await session.execute(query) #Выполняем запрос
    return result.scalars().all() #scalars() — получаем объекты BookModel,.all() — список всех книг

@app.put("/books/{book_id}", response_model=BookSchema)#Это декоратор.Ответ должен соответствовать схеме BookSchema.
async def update_book(                                      #Это объявление асинхронной функции.
    book_id: int,                                           #Берёт book_id из URL приводит к типу int
    data: BookUpdateSchema,              #ожидает JSON в теле запроса проверяет его через Pydantic создаёт объект data
    session: SessionDep                                      #вызывает get_session() передаёт сюда сессию базы данных
):
    book = await session.get(BookModel, book_id)             #SELECT * FROM books WHERE id = book_id;
    if not book:                                             #Если книга не найдена получаем ответ
        raise HTTPException(status_code=404, detail="книга не найдена")
    book.title = data.title                                  #Обновление полей
    book.author = data.author                                #Обновление полей
    await session.commit()                                   #Сохранение в базе
    await session.refresh(book)                              #refresh() заново загружает данные из БД
    return book

