from pymongo import AsyncMongoClient
from models import model


uri = "mongodb://localhost:27017/"
client = AsyncMongoClient(uri)
db = client.get_database("StremioWatchTogether")

UserInformation_Collection = db.get_collection("UserInformation")
Refresh_Token_Collection= db.get_collection("RefreshToken")
Access_Token_Collection = db.get_collection("AccessToken")


async def find_email(email):
    return await UserInformation_Collection.find_one({"email" : email})

async def create_user(user: model.UserCreate):
    new_user = user.model_dump()
    result = await UserInformation_Collection.instert_one(new_user)
    
