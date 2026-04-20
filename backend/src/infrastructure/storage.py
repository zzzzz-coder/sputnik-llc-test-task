from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
STORAGE_DIR = BASE_DIR / "storage" / "files"
STORAGE_DIR.mkdir(parents=True, exist_ok=True)


class FileStorage:
    def save(self, file_path: Path, content: bytes):
        with open(file_path, "wb") as f:
            f.write(content)

    def delete(self, file_path: Path):
        if file_path.exists():
            file_path.unlink()