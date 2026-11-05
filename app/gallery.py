"""Photo storage and bounded gallery indexing."""

from __future__ import annotations

from pathlib import Path


class Gallery:
    def __init__(self, directory: str) -> None:
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def latest(self, limit: int = 24) -> list[Path]:
        files = (item for item in self.directory.glob("AZOTH-*.jpg") if item.is_file())
        return sorted(files, key=lambda item: item.stat().st_mtime, reverse=True)[:limit]

    def count(self) -> int:
        return len(list(self.directory.glob("AZOTH-*.jpg")))
