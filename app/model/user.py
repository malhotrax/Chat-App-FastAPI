from sqlmodel import SQLModel, Field
from pydantic import EmailStr
from uuid import uuid4

class UserCommon(SQLModel):
    name: str
    email: EmailStr = Field(unique= True, index= True)

class User(UserCommon, table = True):
    id: str = Field(default_factory= lambda: str(uuid4()), primary_key= True)
    hashed_password: str 

class UserRegister(UserCommon):
    password: str = Field(min_length= 6)


class UserPublic(UserCommon):
    id: str

class UpdateEmail(SQLModel):
    email: EmailStr
    
class UserLogin(SQLModel):
    email: str
    password: str