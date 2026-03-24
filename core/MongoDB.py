from pymongo import AsyncMongoClient
from core.auth import password_hash
from models import model

uri = "mongodb://localhost:27017/"
client = AsyncMongoClient(uri, uuidRepresentation="standard")
db = client.get_database("StremioWatchTogether")

UserInformation_Collection = db.get_collection("UserInformation")
Refresh_Token_Collection= db.get_collection("RefreshToken")
Access_Token_Collection = db.get_collection("AccessToken")


async def find_email(email):
    return await UserInformation_Collection.find_one({"email" : email})

async def create_user(user: model.UserCreate) -> model.userInDB:
    new_user = model.userInDB(  username        = user.username, 
                                email           = user.email, 
                                hashed_password = user.password)
    await UserInformation_Collection.insert_one(new_user.model_dump())
    return new_user

async def get_user(user_email : str) -> model.userInDB | None:
    result = await UserInformation_Collection.find_one({"email" : user_email})
    if result != None:
        return model.userInDB(**result)
    else:
        return None


async def create_refresh_token(user: model.userInDB) -> model.RefreshToken:
    new_refresh = model.RefreshToken(
            user_id = user.user_id,
            token_type = "Bearer"
            )
    result = await Refresh_Token_Collection.insert_one(new_refresh.model_dump())
    return new_refresh
    
async def find_refresh_token(user: model.userInDB):
    result = await Refresh_Token_Collection.find_one({"user_id" : user.user_id})
    if result != None:
        return model.RefreshToken(**result) 
    else: 
        return False

async def refresh_token_exist(refresh_token : str):
    result = await Refresh_Token_Collection.find_one({"refresh_token" : refresh_token})
    if result != None: 
        return True
    else:
        return False

