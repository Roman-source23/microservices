from uuid import uuid4

from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):

    notification_id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4()),
    )


class NotificationORM(Base):
    __tablename__ = "notification"

    status: Mapped[str] = mapped_column(default='CREATED')
    order_id: Mapped[str]
    amount: Mapped[int]
    create_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=True
    )



