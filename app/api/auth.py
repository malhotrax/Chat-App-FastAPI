from app.model.user import User, UserRegister, UserPublic, UserLogin
from app.core.deps import SessionDep
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from app.core.security import verify_password, create_tokens, hash_password


auth_router = APIRouter(prefix= "/auth")

@auth_router.post("/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep):
    email = form.username
    password = form.password
    # user exist with given email
    user = session.exec(select(User).where(User.email == email)).first()
    if not user:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= " User with given email not found!")
    # check the password
    is_password_correct = verify_password(password= password, hash= user.hashed_password)
    if not is_password_correct:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED,detail= "Wrong password")
    # tokens
    tokens = create_tokens(user.id)

    return {
        "access_token": tokens["access_token"],
        "refresh_token": tokens["refresh_token"]
    }

@auth_router.post("/register")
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
