import jwt
import os
import datetime
from fastapi import HTTPException 

SECRET_KEY = os.getenv('SECRET_KEY')

def jwt_sign(response):

    payload = {
        "id" : response["id"],
        "exp" : datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
    }

    return jwt.encode(payload,SECRET_KEY,algorithm='HS256')

def jwt_verify(token):
    print("hello")
    print(token)
    try:
        return jwt.decode(token,SECRET_KEY,algorithms=["HS256"])
    except (jwt.ExpiredSignatureError,jwt.InvalidTokenError) :
        raise HTTPException(status_code=401, detail="Token is expire or invaild") #{"message": "Token is expire or invaild"}