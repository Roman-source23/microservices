from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager


from app.database import engine, get_db
from app.models import Base

from app.schemas import OrderReadSchema, OrderCreateSchema
from app.service import OrderService
from app.dependencies import get_order_service
from app.rabbitmq import connect_rabbitmq, start_payment_consume


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)

    connection = await connect_rabbitmq()
    await start_payment_consume(connection)

    try:
        yield
    finally:
        await connection.close()

    yield

app = FastAPI(lifespan=lifespan)

@app.get('/orders/{order_id}', response_model=OrderReadSchema)
def get_order(
        order_id:int,
        order_service: OrderService = Depends(get_order_service),
):
    return order_service.get(order_id)



@app.get('/orders', response_model=list[OrderReadSchema])
def get_order(
        order_service: OrderService = Depends(get_order_service),
):
    return order_service.get_all()



@app.post('/orders/', response_model=OrderReadSchema)
def create_order(
        payload: OrderCreateSchema,
        order_service: OrderService = Depends(get_order_service),
):
    return order_service.create(payload)