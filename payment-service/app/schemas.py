from pydantic import BaseModel, ConfigDict


class OrderCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    items: list[OrderItemCreateSchema]


class OrderItemCreateSchema(BaseModel):
    product_id: int
    quantity: int


class OrderItemReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    quantity: int
    product_name: str
    unit_price: int


class OrderReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: int
    status: str
    total_amount: int
    items: list[OrderItemReadSchema]

class PaymentReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    order_id: str
    user_id: int
    amount: int


class PaymentCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    order_id: str
    amount: int



