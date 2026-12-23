from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from app.model.user import UserRegister, User, UserPublic
from app.core.deps import SessionDep
from app.core.security import hash_password, create_tokens


user_router = APIRouter(prefix= "/user")

@user_router.post("/register")
def register(user_register: UserRegister, session: SessionDep):
    user_exist = session.exec(select(User).where(User.email == user_register.email)).first()
    if user_exist:
        raise HTTPException(status_code= status.HTTP_409_CONFLICT, detail= "User with given email already exist")
    # hash_passowrd
    password_hash = hash_password(user_register.password)
    # model User
    user = User(
        name = user_register.name,
        email = user_register.email,
        hashed_password= password_hash
    )
    user_public = UserPublic(
        name = user.name,
        id = user.id,
        email = user.email
    )
    # store user in DB using Session
    session.add(user)
    session.commit()
    # create token 
    tokens = create_tokens(user.id)
    # pass the token
    return {
        "access_token": tokens["access_token"],
        "refresh_token": tokens["refresh_token"],
        "user": user_public
    }

