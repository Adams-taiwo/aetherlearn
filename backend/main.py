from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

from backend.db.session import create_db_and_tables


@asynccontextmanager
async def life_span(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=life_span)


@app.get("/")
def homepage():
    return "Testing Testing Testing"
