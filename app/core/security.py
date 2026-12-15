from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
import jwt
from app.core.config import settings
from jwt import ExpiredSignatureError, InvalidTokenError
from fastapi import HTTPException, status


password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password= password)

def verify_password(password: str, hash: str) -> bool:
    return password_hash.verify(password= password, hash= hash)

def _create_token(user_id: str, token_type: str, lifetime: timedelta) -> str:
    return jwt.encode(
        payload= {
            "sub": user_id,
            "exp": datetime.now(timezone.utc) + lifetime,
            "type": token_type
        },
        key = settings.secret,
        algorithm= settings.algorithm
    )

def create_tokens(user_id: str) -> dict[str, str]:
    return {
        "access_token": _create_token(
            user_id=user_id,
            token_type="access", 
            lifetime= timedelta(minutes=settings.access_token_ex)
        ),
        "refresh_token": _create_token(
            user_id= user_id,
            token_type= "refresh",
            lifetime= timedelta(days= settings.refresh_token_ex)
        )
    }

def decode_token(token: str,token_type: str) -> str:
    try:    
        payload = jwt.decode(
            jwt= token,
            key= settings.secret,
            algorithms= settings.algorithm
        )
    except ExpiredSignatureError:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail="Token Expired")
    except InvalidTokenError:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= "Invalid token")
    if payload["type"] != token_type:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= "Wrong token")
    return payload["sub"]