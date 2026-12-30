import asyncio
from uuid import uuid4

from app.config import NotFoundError, settings

from app.models import PaymentORM
from app.schemas import PaymentReadSchema, PaymentCreateSchema
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.rabbitmq import event_publish_json
from aio_pika.abc import AbstractExchange

class PaymentService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, payment_data: PaymentCreateSchema) -> PaymentORM:
        payment = PaymentORM(
            order_id=payment_data.order_id,
            status='created',
            amount=payment_data.amount,
        )
        self.session.add(payment)
        await self.session.commit()
        return payment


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
        payment: PaymentORM,
        order_id: str,
        amount: int,
        exchange: AbstractExchange
    ):
        await asyncio.sleep(4)

        payment.status = 'succeeded'

        event = {
            'event_id': str(uuid4()),
            'order_id': order_id,
            'amount': amount,
            'status': 'succeeded'
        }


        await self.session.commit()
        await self.session.refresh(payment)

        await event_publish_json(
            exchange,
            settings.payment_succeeded_routing_key,
            data=event,
        )
        return PaymentReadSchema.model_validate(payment)


