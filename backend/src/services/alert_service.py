from src.models import Alert


class AlertService:
    def __init__(self, alert_repo, session):
        self.alert_repo = alert_repo
        self.session = session

    async def list_alerts(self):
        return await self.alert_repo.list()

    async def create_alert(self, file_id: str, level: str, message: str):
        alert = Alert(file_id=file_id, level=level, message=message)
        await self.alert_repo.save(alert)
        await self.session.commit()
        await self.session.refresh(alert)
        return alert