from app import catalog_client
from app.config import NOT_FOUND_ERR

from app.models import PaymentORM
from app.schemas import PaymentReadSchema, PaymentCreateSchema


class PaymentService:
    def __init__(self,session):
        self.session = session
        self.catalog_client = catalog_client

    def create(self, payment_data: PaymentCreateSchema) -> PaymentReadSchema:
        payment = PaymentORM(
            order_id=payment_data.order_id,
            status='created',
            amount=payment_data.amount,
        )
        self.session.add(payment)
        self.session.commit()
        return PaymentReadSchema.model_validate(payment)


    def get(self, payment_id: str):
        payment = self.session.get(payment, payment_id)
        if payment is None:
            raise NOT_FOUND_ERR

        return payment

