from uuid import UUID
from pydantic import BaseModel

class User(BaseModel):
    username: str 
    email: str | None = None

class userInDB(User):
    hashed_passwrod: str

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    user_id : UUID

class AccessToken(BaseModel):
    access_token: str
    token_type: str

class RefreshToken(BaseModel):
    refresh_token: str
    token_type: str


