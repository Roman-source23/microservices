from app import catalog_client
from app.config import NOT_FOUND_ERR

from app.models import Order, OrderItem
from app.schemas import OrderCreateSchema, OrderReadSchema
from app.catalog_client import CatalogClient


class OrderService:
    def __init__(self,session):
        self.session = session
        self.catalog_client = catalog_client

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
            total_amount = [product['unit_price'] for product in products]
            order = Order(user_id=order_data.user_id, status='CREATED', total_amount=total_amount)
            self.session.add(order)
            self.session.flush()
            order.items = [OrderItem(order_id=order.id, **product) for product in products]
            self.session.commit()

            return OrderReadSchema.model_validate(Order)


    def get_order(self, order_id: str):
        order = self.session.get(Order, order_id)
        if order is None:
            raise NOT_FOUND_ERR

        return order

