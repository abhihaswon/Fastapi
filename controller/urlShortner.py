from connection import db_engine,text
from authentication.jwtauth import userAuth
from fastapi import Depends, HTTPException
from fastapi.responses import RedirectResponse
from pydanticModel import urlShortnerModel
import secrets
import string

def genrate_url_shortner(data:urlShortnerModel,user = Depends(userAuth)):

    userid = user["id"]
    
    ogurl = str(data.url)
    charc = string.ascii_letters + string.digits
    shorturl = "".join(secrets.choice(charc) for _ in range(0,6))

    with db_engine.connect() as con:
        data = con.execute(text('SELECT shorturl FROM urlshortner WHERE user_id = :userid AND ogurl = :ogurl'),{"userid":userid,"ogurl":ogurl}).mappings().first()

    if data:
        return {"url":data["shorturl"]}
    else:
        with db_engine.begin() as con:
            result = con.execute(text('INSERT INTO urlshortner(user_id,ogurl,shorturl) VALUES(:user_id,:ogurl,:shorturl)'), {
                "user_id" : userid,
                "ogurl" : ogurl,
                "shorturl" : shorturl
                })    
    if result.rowcount > 0: 
        with db_engine.connect() as con:
            data = con.execute(text('SELECT shorturl FROM urlshortner WHERE user_id = :userid AND ogurl = :ogurl'),{"userid":userid,"ogurl":ogurl}).mappings().first()
            
        return {"shorturl":data["shorturl"]} 
    else: raise HTTPException(status_code=500,detail="Something went wrong")


def shortUrlRedirect(url:str):
    with db_engine.connect() as con:
        result = con.execute(text('SELECT ogurl FROM urlshortner WHERE shorturl = :url'),{"url":url}).mappings().first()
    if not result: raise HTTPException(status_code=400,detail="Please Genrate shorturl")
    return RedirectResponse( url=result["ogurl"],status_code=302)


def dashboard(user = Depends(userAuth)):
    userid = user["id"]

    with db_engine.connect() as con:
        data = con.execute(text('SELECT ogurl,shorturl FROM urlshortner WHERE user_id = :userid'),{"userid":userid}).mappings().all()
    if not data: raise HTTPException(status_code=400,detail="User dont have any shorturl")
    return {"Dashboard":data}