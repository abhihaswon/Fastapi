from fastapi import FastAPI,APIRouter
from controller.user import UserLogin,UserSignup

app = FastAPI()
router = APIRouter(prefix='/api')

router.post('/signup')(UserSignup)
router.post('/login')(UserLogin)

