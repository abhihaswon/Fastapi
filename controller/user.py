from connection import db_engine
from connection import text
from pydanticModel import UserSignUpModel,UserLoginModel
from security.passhashing import hashing,checkHash
from fastapi import HTTPException, Response, Cookie, Depends
from services.jwt import jwt_verify,jwt_sign
from ratelimiter import rateLimiter


async def UserSignup(user:UserSignUpModel):
    password = user.password
    hash_pwd = hashing(password)
    user.password = hash_pwd
    try :
        async with db_engine.begin() as con:
            await con.execute(text("INSERT INTO users(name,age,email,gender,hash) VALUES(:name,:age,:email,:gender,:password)"),user.model_dump())
        return {"message" : "Signup successfully"}
    except:
         raise HTTPException(status_code=500,detail="Something went wrong")



async def UserLogin(user:UserLoginModel,response:Response):
    password = user.password
    async with db_engine.connect() as con:
        user_data = await con.execute(text('SELECT * FROM users WHERE email = :email'),user.model_dump())
    user_data = user_data.mappings().first()
    if not user_data: return {"message":"Please Signup first"}
    
    #print(users)
    hash = user_data["hash"]
    isMatch = checkHash(password,hash)
    if not isMatch: return{"message":"Invailid Password"}
    token = jwt_sign(user_data)
    response.set_cookie(key='jwttoken',value=token)
    return {"message":"Login successfully"}
    
    

