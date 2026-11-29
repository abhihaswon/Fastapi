from fastapi import FastAPI,APIRouter
from controller.urlShortner import genrate_url_shortner,shortUrlRedirect

router = APIRouter(prefix='/api')

router.post('/genrate')(genrate_url_shortner)

router.get('/{url}')(shortUrlRedirect)