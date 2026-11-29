from fastapi import APIRouter
from controller.user import UserLogin,UserSignup


router = APIRouter(prefix='/api')

router.post('/signup')(UserSignup)
router.post('/login')(UserLogin)

