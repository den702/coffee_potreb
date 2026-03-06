import time
import asyncio
from fastapi import FastAPI,BackgroundTasks

app=FastAPI()

def sync_task():
    time.sleep(3)
    print(f"отправлен email")# Это обычная (синхронная) функция. блокирует поток на 3 секунды.После задержки выводит в консоль:
    #time.sleep() блокирует поток.Но в случае BackgroundTasks FastAPI запускает её после ответа клиенту, поэтому пользователь не ждёт 3 секунды.

async def async_task():
    await asyncio.sleep(3)
    print(f"Сделан запрос в стороннний API") #await asyncio.sleep(3) — неблокирующая задержка.
    # await освобождает event loop — сервер может обрабатывать другие запросы.

@app.post('/')
async def some_route(bg_tasks:BackgroundTasks):#bg_tasks: BackgroundTasks — FastAPI автоматически внедряет объект
                                               # для фоновых задач (Dependency Injection)
    bg_tasks.add_task(sync_task) #Регистрирует sync_task FastAPI выполнит её после отправки ответа клиенту "отправлен email"
    #await async_task()ждать 3 сек
    return{"ok":True}