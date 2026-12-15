from app.model.user import User, UserRegister, UserPublic, UserLogin
from app.core.deps import SessionDep
from fastapi import APIRouter

auth_router  = APIRouter("/auth")


@auth_router.post("/login")
def login(user_login: UserLogin, session: SessionDep)