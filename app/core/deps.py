from typing import Annotated
from sqlmodel import Session
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from app.db.db import get_session
from app.model.user import User
from app.core.security import decode_token
from sqlmodel import select

"""
Authorization: Bearer Token
"""

oauth_schema = OAuth2PasswordBearer("/api/v1/auth/login")
SessionDep = Annotated[Session, Depends(get_session)]

def get_current_user(token: Annotated[str, Depends(oauth_schema)], session: SessionDep):
    user_id = decode_token(token = token, token_type= "access")
    user = session.exec(select(User).where(User.id == user_id)).first()
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]

        
