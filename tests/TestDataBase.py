import asyncio
from core import MongoDB

def test_create_user():
    username = "testuser"
    email = "testuser@local"
    password = "testpassword"

    asyncio.run(MongoDB.create_user(username, email, password))

def test_find_email():
    email = "doesnotexist@local.com"
    asyncio.run(MongoDB.find_email(email))

#test_create_user()
#test_find_email()

