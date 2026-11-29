from pydantic import BaseModel,HttpUrl

class UserSignUpModel(BaseModel):
    name:str
    age:int
    email:str
    gender:str
    password:str

class UserLoginModel(BaseModel):
    email:str
    password:str

class urlShortnerModel(BaseModel):
    url:HttpUrl
    