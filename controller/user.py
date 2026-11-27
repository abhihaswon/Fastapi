from connection import db_engine
from connection import text
from pydanticModel import UserSignUpModel,UserLoginModel
from security.passhashing import hashing,checkHash

def UserSignup(user:UserSignUpModel):
    password = user.password
    hash_pwd = hashing(password)
    user.password = hash_pwd
    with db_engine.begin() as con:
        con.execute(text("INSERT INTO users(name,age,email,gender,hash) VALUES(:name,:age,:email,:gender,:password)"),user.model_dump())
        
    return {"message" : "Signup successfully"}


def UserLogin(user:UserLoginModel):
    password = user.password
    with db_engine.connect() as con:
        user = con.execute(text('SELECT * FROM users WHERE email = :email'),user.model_dump()).mappings().all()

    if not user: return {"message":"Please Signup first"}
    
    #print(users)
    hash = user[0]["hash"]
    isMatch = checkHash(password,hash)
    if not isMatch: return{"message":"Invailid Password"}
    return {"message":"Login successfully"}



