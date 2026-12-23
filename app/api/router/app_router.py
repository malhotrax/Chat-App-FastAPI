from fastapi import APIRouter
from app.api.user import user_router
from app.api.auth import auth_router

app_router =  APIRouter(prefix= "/api/v1")

app_router.include_router(user_router)
app_router.include_router(auth_router)

