import asyncio
import select
from uuid import uuid4

from app.config import NotFoundError, settings

from app.models import PaymentORM
from app.schemas import PaymentReadSchema, PaymentCreateSchema
from sqlalchemy.ext.asyncio import AsyncSession
from app.rabbitmq import event_publish_json
from aio_pika.abc import AbstractExchange

class PaymentService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, payment_data: PaymentCreateSchema) -> PaymentReadSchema:
        payment = PaymentORM(
            order_id=payment_data.order_id,
            status='created',
            amount=payment_data.amount,
        )
        self.session.add(payment)
        await self.session.commit()
        return PaymentReadSchema.model_validate(payment)


    async def get(self, payment_id: str):
        payment = await self.session.get(payment, payment_id)
        if payment is None:
            raise NotFoundError

        return payment

    async def get_all(self):
        stmt = select(PaymentORM)
        return list((await self.session.scalars(stmt)).all())


    async def complete_payment(
        self,
        user_id: str,
        event_id: str,
        amount: int,
        payment: PaymentORM, 
        exchange: AbstractExchange
    ):
        await asyncio.sleep(4)

        payment.status = 'succeeded'

        event = {
            'event_id': str(uuid4()),
            'order_id': event_id,
            'user_id': user_id,
            'amount': amount,
            'status': 'secceeded'
        }


        await self.session.commit()

        await event_publish_json(exchange, settings.payment.seceeded.routing.key, data=event)
