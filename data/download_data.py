"""Скачивает и распаковывает датасет проекта в data/fashion_project_dataset/."""

import io
import urllib.request
import zipfile
from pathlib import Path

DATA_URL = (
    "https://code.s3.yandex.net/thefirstprofession/nod/"
    "fashion_project_dataset.zip"
)
DATA_DIR = Path(__file__).resolve().parent


def main() -> None:
    """Загружает архив по DATA_URL и распаковывает его рядом со скриптом."""
    target = DATA_DIR / "fashion_project_dataset" / "images"
    if target.exists():
        print(f"Датасет уже на месте: {target}")
        return
    with urllib.request.urlopen(DATA_URL) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    archive.extractall(DATA_DIR)
    print(f"Датасет распакован в {DATA_DIR}")


if __name__ == "__main__":
    main()
