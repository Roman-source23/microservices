from pydantic import BaseModel, ConfigDict, field_validator


class OrderCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    items: list[OrderItemCreateSchema]


class OrderItemCreateSchema(BaseModel):
    product_id: str
    quantity: int


class OrderItemReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: str
    quantity: int
    product_name: str
    unit_price: int


class OrderReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: str = '1'
    status: str
    total_amount: int
    items: list[OrderItemReadSchema]

    @field_validator('user_id', mode='before')
    @classmethod
    def default_user_id_when_missing(cls, value):
        return '1' if value is None else value


class PaymentReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)




