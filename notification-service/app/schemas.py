from pydantic import BaseModel, ConfigDict


class NotificationReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    notification_id: str
    order_id: str
    amount: int
    status: str
