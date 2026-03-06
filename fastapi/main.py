from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel
app = FastAPI()

#СОЗДАЕМ СПИСОК КНИГ
books = [
    {
        "id": 1,
        "title": "Ассинхронность в Python",
        "author": "Мэттью"
    },
    {
        "id": 2,
        "title": "Backend разработка в Python",
        "author": "Артём"
    }
]

#ПОЛУЧИТЬ ВСЕ КНИГИ
@app.get("/books",
        tags=["Книги"],
        summary=["Получить все"])
def read_books():
    return books

#ПОЛУЧИТЬ КОНКРЕТНУЮ КНИГУ
@app.get("/books/{book_id}",
        tags=["Книги"],
        summary=["Получить конкретную книгу"]
        )
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="книга не найдена")

class NewBook(BaseModel):
    title: str
    author:str

#ДОБАВИТЬ КНИГУ
@app.post("/books",
        tags=["Книги"],
        summary=["Добавить книгу "]
        )
def create_book(new_book:NewBook):
    books.append({
        "id": len(books)+1,
        "title": new_book.title,
        "author": new_book.author
    })
    return{"success":True, "message":"Книга добавлена"}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)