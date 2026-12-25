from datetime import time

from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager

from app.database import engine
from app.models import Base

from app.schemas import PaymentReadSchema, PaymentCreateSchema
from app.dependencies import get_order_service
from app.service import PaymentService


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI()

@app.get('/payments/{payment_id}', response_model=PaymentReadSchema)
def get_payment(
        payment_id: int,
        payment_service: PaymentService = Depends(get_order_service),
):
    return payment_service.get(payment_id)


@app.post('/payments/', response_model=PaymentReadSchema)
def create_payment(
        payload: PaymentCreateSchema,
        payment_service: PaymentService = Depends(get_order_service),
):
    payment = payment_service.create(payload)
    time.sleep(3)

    publish_success_payment=()