import asyncio
from fastapi import FastAPI
from notification_svc.infrastructure.utils.consumer import consume
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(consume())
    yield
    task.cancel()
app = FastAPI(lifespan=lifespan)
