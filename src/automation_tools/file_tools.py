from __future__ import annotations

from pathlib import Path
import shutil


FILE_GROUPS = {
    ".csv": "data",
    ".xlsx": "data",
    ".json": "data",
    ".txt": "notes",
    ".md": "notes",
    ".jpg": "images",
    ".png": "images",
    ".pdf": "documents",
    ".docx": "documents",
}


def target_folder_for(path: Path) -> str:
    return FILE_GROUPS.get(path.suffix.lower(), "others")


def organize_files(source_dir: Path, dry_run: bool = False) -> list[tuple[Path, Path]]:
    if not source_dir.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    planned_moves: list[tuple[Path, Path]] = []
    for item in source_dir.iterdir():
        if item.is_dir():
            continue
        folder_name = target_folder_for(item)
        target_dir = source_dir / folder_name
        target_path = target_dir / item.name
        planned_moves.append((item, target_path))

    if not dry_run:
        for item, target_path in planned_moves:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(target_path))

    return planned_moves
