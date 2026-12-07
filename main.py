from fastapi import FastAPI, Depends
from dotenv import load_dotenv
load_dotenv()
from routes.usersRoutes import router as authrouter
from routes.urlshortner import router as urlshortner
from ratelimiter import rateLimiter


app = FastAPI(
    dependencies = [Depends(rateLimiter)]
)

app.include_router(authrouter)
app.include_router(urlshortner)


