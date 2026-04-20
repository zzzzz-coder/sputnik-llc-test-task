from sqlalchemy import select
from src.models import Alert


class AlertRepository:
    def __init__(self, session):
        self.session = session

    async def list(self):
        result = await self.session.execute(
            select(Alert).order_by(Alert.created_at.desc()).limit(100)
        )
        return result.scalars().all()

    async def save(self, alert: Alert):
        self.session.add(alert)