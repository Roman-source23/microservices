from uuid import uuid4

from sqlalchemy import String, DateTime, func, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4()),
    )


class Order(Base):
    __tablename__ = "orders"

    user_id: Mapped[str | None] = mapped_column(String, nullable=True)
    status: Mapped[str]
    total_amount: Mapped[int]
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
            server_default=func.now(),
            nullable=False,
)
    items: Mapped[list[OrderItem]] = relationship('OrderItem', back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_items"

    order_id: Mapped[str] = mapped_column(ForeignKey('orders.id'), primary_key=True)
    product_id: Mapped[str]
    product_name: Mapped[str]
    quantity: Mapped[int]
    unit_price: Mapped[int]
    order: Mapped[Order] = relationship(
        'Order', 
        back_populates="items",
    )
