import json

import aio_pika
from aio_pika.abc import AbstractRobustConnection, AbstractIncomingMessage, AbstractExchange

from app.config import settings
from app.database import SessionLocal
from app.models import NotificationORM


async def connect_rabbitmq(url: str) -> AbstractRobustConnection:
    return await aio_pika.connect_robust(url)


async def declare_notifications_exchange(
        channel,
        exchange_name: str,
):
    return await channel.declare_exchange(
        exchange_name,
        aio_pika.ExchangeType.DIRECT,
        durable=True,
    )


async def event_publish_json(
        exchange: AbstractExchange,
        routing_key: str,
        data: dict
):
    message = aio_pika.Message(json.dumps(data).encode())
    await exchange.publish(message, routing_key=routing_key)


async def handle_payment_events(message: AbstractIncomingMessage):
    async with message.process():
        event = json.loads(message.body.decode('utf-8'))
        async with SessionLocal() as session:
            notification = NotificationORM(
                order_id=event["order_id"],
                amount=event["amount"],
                status=event["status"],
            )
            session.add(notification)
            await session.commit()


async def start_payment_consume(connection: AbstractRobustConnection):
    channel = await connection.channel()
    exchange = await channel.declare_exchange(
        settings.payment_exchange_name,
        aio_pika.ExchangeType.DIRECT,
        durable=True,
    )
    queue = await channel.declare_queue("notification.payment.results", durable=True)
    await queue.bind(exchange, routing_key=settings.payment_succeeded_routing_key)
    await queue.consume(handle_payment_events)
