from fastapi import FastAPI,HTTPException,Depends
from authx import AuthX,AuthXConfig
from pydantic import BaseModel
from starlette.responses import Response

app=FastAPI()                                             #Создаётся экземпляр FastAPI.

config=AuthXConfig()                                      #Создаём объект конфигурации.
config.JWT_SECRET_KEY="SECRET_KEY"                        #Секретный ключ для подписи JWT.В реальном проекте хранится в .env.
config.JWT_ACCESS_COOKIE_NAME="MY_TOKEN"                  #Имя cookie, в котором будет храниться токен.
config.JWT_TOKEN_LOCATION=["cookies"]                     #Говорим AuthX:Токен нужно искать в cookies, а не в заголовках

security=AuthX(config=config)                             #Создаём объект безопасности, который:создаёт токены,
                                                          #проверяет токены,управляет авторизацией

class UserLoginSchema(BaseModel):                         #Это модель входных данных.
    username: str
    password: str
@app.post("/login")                                       #Создаём POST маршрут /login.
def login(creds:UserLoginSchema,response:Response):       #creds — данные пользователя (автоматически парсятся из JSON)
                                                          # response — объект ответа (чтобы установить cookie)
    if creds.username=="test" and creds.password=="test": #Примитивная проверка логина/пароля.
        token=security.create_access_token(uid='12345')   #Создаётся JWT токен.Внутри токена будет payload(12345):
        response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token) #Устанавливаем cookie:Имя → "MY_TOKEN"Значение → сам JWT
        return {"access_token":token}                     #Дополнительно возвращаем токен в JSON.
    raise HTTPException(status_code=401, detail="incorrect username")#Если данные неверные → возвращаем ошибку 401

@app.get("/protected",dependencies=[Depends(security.access_token_required)])# Эндпоинт GET Берёт cookie "MY_TOKEN"
                                                          #Проверяет: есть ли токен,валиден ли он,не истёк ли срок
def protected():
    return{"data":"TOP_SECRET"}                           #Если токен валиден — возвращается секретная информация.



'''Клиент → POST /login
             ↓
           проверка логина
             ↓
          создаётся JWT
             ↓
          cookie MY_TOKEN=JWT


Клиент → GET /protected
         ↓
cookie автоматически отправляется
       ↓
AuthX проверяет токен
     ↓
Если валиден → доступ разрешён'''