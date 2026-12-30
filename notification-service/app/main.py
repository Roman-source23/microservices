from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends

from app.config import settings
from app.database import engine
from app.models import Base
from app.rabbitmq import connect_rabbitmq, start_payment_consume
from app.schemas import NotificationReadSchema
from app.service import NotificationService
from app.dependencies import get_notification_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as database_connection:
        await database_connection.run_sync(Base.metadata.create_all)

    connection = await connect_rabbitmq(url=settings.rabbitmq_url)
    await start_payment_consume(connection)
    try:
        yield
    finally:
        await connection.close()
        await engine.dispose()

app = FastAPI(lifespan=lifespan)


@app.get('/notifications', response_model=list[NotificationReadSchema])
async def get_notifications(
        notification_service: NotificationService = Depends(get_notification_service),
):
    return await notification_service.get_all()


@app.get('/notifications/{notification_id}', response_model=NotificationReadSchema)
async def get_notification(
        notification_id: str,
        notification_service: NotificationService = Depends(get_notification_service)
):
    return await notification_service.get(notification_id)

