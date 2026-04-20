from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import os


def get_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} is not set")
    return value


DB_URL = (
    f"postgresql+asyncpg://{get_env('POSTGRES_USER')}:"
    f"{get_env('POSTGRES_PASSWORD')}@{get_env('POSTGRES_HOST')}:"
    f"{get_env('PGPORT')}/{get_env('POSTGRES_DB')}"
)

engine = create_async_engine(DB_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)