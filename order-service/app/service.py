from sqlalchemy import select
from app.config import settings
from sqlalchemy.orm import Session
from app.config import NotFoundError

from app.models import Order, OrderItem
from app.schemas import OrderCreateSchema, OrderReadSchema
from .api_clients import PaymentClient, CatalogClient


class OrderService:
    def __init__(
        self, 
        session = Session,
        
    ):
        self.session = session
        self.catalog_client = CatalogClient(settings.catalog_service_url)
        self.payment_client = PaymentClient(settings.payment_service_url)

    def create(self, order_data: OrderCreateSchema) -> OrderReadSchema:
        products = []
        for item in order_data.items:
            product = self.catalog_client.get_product(item.product_id)
            products.append({
                'product_id': product['id'],
                'product_name': product['name'],
                'quantity': item.quantity,
                'unit_price': product['price']
            })

        total_amount = sum(product['unit_price'] * product['quantity'] for product in products)
        order = Order(
            user_id=order_data.user_id,
            status='CREATED',
            total_amount=total_amount,
        )
        self.session.add(order)
        self.session.flush()  # Генерирует order.id до вызова payment-service.

        order.items = [OrderItem(order_id=order.id, **product) for product in products]
        self.session.commit()

        self.payment_client.create_payment(
            order_id=order.id,
            user_id=order.user_id,
            amount=total_amount,
        )

        return OrderReadSchema.model_validate(order)


    def get_order(self, order_id: str):
        order = self.session.get(Order, order_id)
        if order is None:
            raise NotFoundError

        return order

    def get_all(self):
        stmt = select(Order)
        return list(self.session.scalars(stmt).all())

