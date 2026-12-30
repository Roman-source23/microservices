from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import NotificationORM


class NotificationService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self, notification_id: str):
        notification = await self.session.get(NotificationORM, notification_id)
        if notification is None:
            raise HTTPException(status_code=404, detail="Notification not found")
        return notification


    async def get_all(self):
        stmt = select(NotificationORM)
        return list((await self.session.scalars(stmt)).all())


