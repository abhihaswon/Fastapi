from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()
from routes.usersRoutes import router


app = FastAPI()

app.include_router(router)


