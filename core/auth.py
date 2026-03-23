from fastapi import APIRouter, Depends

from typing import Annotated
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from models import model

from core import MongoDB

router = APIRouter() 

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
common_auth = Annotated[str, Depends(oauth2_scheme)]

def hash_password(password):

@router.post("/token")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    pass

@router.post("/register")
async def register(user: model.UserCreate):
    userexist = MongoDB.find_email(user.email)
    if userexist is None:
