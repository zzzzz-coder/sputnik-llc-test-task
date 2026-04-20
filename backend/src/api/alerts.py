from fastapi import APIRouter
from src.infrastructure.db import async_session_maker
from src.repositories.alert_repository import AlertRepository
from src.services.alert_service import AlertService

router = APIRouter()


@router.get("/")
async def list_alerts():
    async with async_session_maker() as session:
        service = AlertService(AlertRepository(session), session)
        return await service.list_alerts()