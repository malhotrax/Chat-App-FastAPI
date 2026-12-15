from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.db import init_db, dispose_engine
from app.api.router.app_router import app_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
    dispose_engine()

app = FastAPI(lifespan= lifespan)
app.include_router(app_router)