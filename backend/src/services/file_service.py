import mimetypes
from pathlib import Path
from uuid import uuid4

from src.models import StoredFile
from src.infrastructure.storage import STORAGE_DIR, FileStorage


class FileService:
    def __init__(self, file_repo, session, storage: FileStorage):
        self.file_repo = file_repo
        self.session = session
        self.storage = storage

    async def list_files(self):
        return await self.file_repo.list()

    async def get_file(self, file_id: str):
        file = await self.file_repo.get(file_id)
        if not file:
            raise ValueError("File not found")
        return file

    async def create_file(self, title: str, upload_file):
        file_id = str(uuid4())
        suffix = Path(upload_file.filename or "").suffix
        stored_name = f"{file_id}{suffix}"
        stored_path = STORAGE_DIR / stored_name

        content = await upload_file.read()

        if not content:
            raise ValueError("File is empty")

        self.storage.save(stored_path, content)

        file_item = StoredFile(
            id=file_id,
            title=title,
            original_name=upload_file.filename or stored_name,
            stored_name=stored_name,
            mime_type=upload_file.content_type
            or mimetypes.guess_type(stored_name)[0]
            or "application/octet-stream",
            size=len(content),
            processing_status="uploaded",
        )

        await self.file_repo.save(file_item)
        await self.session.commit()
        await self.session.refresh(file_item)

        return file_item

    async def update_file(self, file_id: str, title: str):
        file = await self.get_file(file_id)
        file.title = title
        await self.session.commit()
        await self.session.refresh(file)
        return file

    async def delete_file(self, file_id: str):
        file = await self.get_file(file_id)

        stored_path = STORAGE_DIR / file.stored_name
        self.storage.delete(stored_path)

        await self.file_repo.delete(file)
        await self.session.commit()

    async def get_file_path(self, file_id: str):
        file = await self.get_file(file_id)
        path = STORAGE_DIR / file.stored_name

        if not path.exists():
            raise ValueError("Stored file not found")

        return file, path