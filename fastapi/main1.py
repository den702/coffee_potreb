
from fastapi import FastAPI
import uvicorn
app = FastAPI()


@app.get("/", summary="главная ручка", tags=['ОСНОВНЫЕ РУЧКИ'])
def home():
    return "Hello World"

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)