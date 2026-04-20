from sqlalchemy import select
from src.models import StoredFile


class FileRepository:
    def __init__(self, session):
        self.session = session

    async def get(self, file_id: str):
        return await self.session.get(StoredFile, file_id)

    async def list(self):
        result = await self.session.execute(
            select(StoredFile).order_by(StoredFile.created_at.desc()).limit(100)
        )
        return result.scalars().all()

    async def save(self, file: StoredFile):
        self.session.add(file)

    async def delete(self, file: StoredFile):
        await self.session.delete(file)