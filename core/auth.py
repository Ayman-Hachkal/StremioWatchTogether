from fastapi import APIRouter, Depends, HTTPException, Request

from typing import Annotated
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pymongo import common
from models import model

from pwdlib import PasswordHash

import jwt 

import 

from core import MongoDB

router = APIRouter() 

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
common_auth = Annotated[str, Depends(oauth2_scheme)]
password_hash = PasswordHash.recommended()

def hash_password(password):
    return password_hash.hash(password)

def verify_password(plain_password : str, hashed_password : str):
    return password_hash.verify(plain_password, hashed_password)

async def authenticate_user(user : model.authUser) -> model.userInDB| bool:
    DBuser : model.userInDB | None = await MongoDB.get_user(user)
    if DBuser == None: 
        return False
    elif not verify_password(user.plain_password, DBuser.hashed_password):
        return False
    return DBuser 

    
async def check_refresh_token(request : Request):
    refresh_token = request.cookies.get("refresh_token")
    await MongoDB.refresh_token_exist(request.cookies.get("refresh_token"))


@router.get("/token")


@router.post("/token")
async def token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):



@router.post("/login")
async def login(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
        ) -> model.RefreshToken:

    authUser : model.authUser = model.authUser( email = form_data.username, 
                                                plain_password = form_data.password)

    user : model.userInDB | bool = await authenticate_user(authUser)

    if user == False != type(user) is bool:
        raise HTTPException(400, "Incorrect Username or Password")

    elif (type(user) is bool):
        raise HTTPException(400, "Incorrect Username or Password")

    refresh_token : model.RefreshToken | bool = await MongoDB.find_refresh_token(user)

    if refresh_token == False: 
        new_refresh_token : model.RefreshToken = await MongoDB.create_refresh_token(user)
        return new_refresh_token

    return refresh_token

    

@router.post("/register")
async def register(user: model.UserCreate) -> model.RefreshToken | int:
    userexist = MongoDB.find_email(user.email)
    print(userexist)
    if userexist is None:
        user.password = hash_password(user.password)
        userdb = await MongoDB.create_user(user)
        refresh_token : model.RefreshToken = await MongoDB.create_refresh_token(userdb)
        return refresh_token
    else:
        return 1
