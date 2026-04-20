from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from fastapi.responses import FileResponse

from src.infrastructure.db import async_session_maker
from src.infrastructure.storage import FileStorage
from src.repositories.file_repository import FileRepository
from src.services.file_service import FileService

router = APIRouter()


def get_service(session):
    return FileService(FileRepository(session), session, FileStorage())


@router.get("/")
async def list_files():
    async with async_session_maker() as session:
        service = get_service(session)
        return await service.list_files()


@router.post("/", status_code=201)
async def create_file(title: str = Form(...), file: UploadFile = File(...)):
    async with async_session_maker() as session:
        service = get_service(session)
        try:
            file_item = await service.create_file(title, file)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        return file_item


@router.get("/{file_id}")
async def get_file(file_id: str):
    async with async_session_maker() as session:
        service = get_service(session)
        try:
            return await service.get_file(file_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="File not found")


@router.delete("/{file_id}", status_code=204)
async def delete_file(file_id: str):
    async with async_session_maker() as session:
        service = get_service(session)
        try:
            await service.delete_file(file_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="File not found")


@router.get("/{file_id}/download")
async def download_file(file_id: str):
    async with async_session_maker() as session:
        service = get_service(session)
        try:
            file, path = await service.get_file_path(file_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="File not found")

        return FileResponse(path=path, filename=file.original_name)