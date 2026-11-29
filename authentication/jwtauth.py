from services.jwt import jwt_verify
from fastapi import Cookie,HTTPException

def userAuth(jwttoken:str = Cookie(None)):
    print(jwttoken)
    print("auth")
    user = jwt_verify(jwttoken)
    return user
    print(user)
    
