from pydantic import BaseModel,HttpUrl,EmailStr

class UserSignUpModel(BaseModel):
    name:str
    age:int
    email:EmailStr
    gender:str
    password:str

class UserLoginModel(BaseModel):
    email:str
    password:str

class urlShortnerModel(BaseModel):
    url:HttpUrl
    