from fastapi import FastAPI
from routes import base, data
from pymongo import AsyncMongoClient
from contextlib import asynccontextmanager
from helpers.config import get_settings, Settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    settings = get_settings()

    app.mongo_conn = AsyncMongoClient(settings.MONGODB_URL)
    app.db_client = app.mongo_conn[settings.MONGODB_DATABASE]

    yield

    # Shutdown
    await app.mongo_conn.close()

app = FastAPI(lifespan=lifespan)


app.include_router(base.base_router)
app.include_router(data.data_router)

