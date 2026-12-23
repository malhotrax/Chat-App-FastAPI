from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from app.model.user import UserRegister, User, UserPublic
from app.core.deps import SessionDep
from app.core.security import hash_password, create_tokens
from app.core.deps import CurrentUser


user_router = APIRouter(prefix= "/user")


@user_router.get("/current")
def get_current_user(current_user: CurrentUser,session: SessionDep):
    print("Hello")
    user_id = current_user.id
    user = session.exec(select(User).where(User.id == user_id)).first()
    return user

