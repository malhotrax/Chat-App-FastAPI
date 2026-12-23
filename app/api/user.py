from fastapi import APIRouter, HTTPException, status
from sqlmodel import select

from app.model.user import UserRegister, User, UserPublic, UpdateEmail
from app.core.deps import SessionDep
from app.core.security import hash_password, create_tokens
from app.core.deps import CurrentUser


user_router = APIRouter(prefix= "/user")


@user_router.get("/current")
def get_current_user(current_user: CurrentUser,session: SessionDep):
    user_id = current_user.id
    user = session.get(User, user_id)
    return user

@user_router.post("/update/email")
def update_email(update_email: UpdateEmail,current_user: CurrentUser, session: SessionDep):
    taken = session.exec(select(User).where(User.email == update_email.email)).first()
    if taken:
        raise HTTPException(status_code= status.HTTP_409_CONFLICT, detail= "Email already exist")
    current_user.email = update_email.email
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return {"message":"Email updated successfully"}