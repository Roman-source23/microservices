from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager

from sqlalchemy.orm import Session

from app.database import engine, get_db
from app.models import Base

from app.schemas import OrderReadSchema, OrderCreateSchema
from app.service import OrderService
from app.dependencies import get_order_service


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI()

@app.get('/orders/{order_id}', response_model=OrderReadSchema)
def get_order(
        order_id:int,
        order_service: OrderService = Depends(get_order_service),
):
    return order_service.get(order_id)


@app.post('/orders/', response_model=OrderReadSchema)
def create_order(
        payload: OrderCreateSchema,
        order_service: OrderService = Depends(get_order_service),
):
    return order_service.create(payload)