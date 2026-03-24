import uuid
from pydantic import BaseModel, Field

class User(BaseModel):
    username: str | None = None
    email: str | None = None

class userInDB(User):
    user_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    hashed_password : str

class authUser(User):
    plain_password : str

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class AccessToken(BaseModel):
    access_token : str
    token_type : str

class RefreshToken(BaseModel):
    user_id : uuid.UUID
    refresh_token : uuid.UUID = Field(default_factory=uuid.uuid4) 
    token_type : str


