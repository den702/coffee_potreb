from pydantic import  BaseModel,Field,EmailStr,ConfigDict
import uvicorn
from fastapi import FastAPI
app=FastAPI()


data = {
    "email":"abc@mail.ru",
    "bio":"10символов",
    "age":12
}


data_wo_age = {
    "email":"abc@mail.ru",
    "bio":"10символов"
    #"gender":"male",
    #"birthday":"2022"
}


class UserSchema(BaseModel):
    email: EmailStr
    bio: str | None = Field(max_length=10)
    model_config = ConfigDict(extra='forbid')
users=[]
@app.post("/users")
def add_user(user: UserSchema):
    users.append(user)
    return {"ok": True, "message": "юзер добавлен"}


@app.get("/users")
def get_users() -> list[UserSchema]:
    return users


#class UserAgeSchema(UserSchema):
#    age: int=Field(ge=0,le=130)

#print(repr(UserSchema(**data_wo_age)))
#print(repr(UserAgeSchema(**data)))

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)