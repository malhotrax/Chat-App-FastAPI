from fastapi import APIRouter, Depends
from app.api.user import user_router
from app.api.auth import auth_router
from app.core.deps import get_current_user


app_router =  APIRouter(prefix= "/api/v1")

app_router.include_router(router= user_router, dependencies= [Depends(get_current_user)])
app_router.include_router(auth_router)

