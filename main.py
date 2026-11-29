from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()
from routes.usersRoutes import router as authrouter
from routes.urlshortner import router as urlshortner


app = FastAPI()

app.include_router(authrouter)
app.include_router(urlshortner)


