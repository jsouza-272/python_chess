import pygame
import os
from pathlib import Path
from src.errors.LoadFileError import (
    LoadFileError, InvalidParrent, FileNotExistsError,
    InvalidFile, InvalidExtension, InvalidPath
    )
from src.consts import (
    ASSETS_DIR, TABLE_PATH,
    PIECES_DIRS,DIAMOND_PATH
)


def load_image(file_path: Path, scale: int) -> pygame.Surface:
    parse_path(file_path)
    try:
        image = pygame.image.load(file_path)
        if scale == 1:
            return image
        return pygame.transform.scale_by(
            image,
            scale
            )
    except OSError:
        raise LoadFileError(file_path=file_path)


def parse_path(file_path: Path) -> None:
    if not file_path.exists():
        raise FileNotExistsError(file_path=file_path)
    elif not file_path.is_file():
        raise InvalidPath(file_path=file_path)
    elif not file_path.parent.is_relative_to(ASSETS_DIR):
        print(file_path.parent)
        raise InvalidParrent(file_path=file_path)
    elif (len(file_path.parts) == 3 and
          file_path.parts[1] not in PIECES_DIRS):
        raise InvalidParrent(file_path=file_path)
    elif file_path.stem not in ("WHITE", "BLACK",
                                TABLE_PATH.stem, DIAMOND_PATH.stem):
        print(1)
        raise InvalidFile(file_path=file_path)
    elif file_path.suffix != ".svg":
        print(2)
        raise InvalidExtension(file_path=file_path)
    elif not os.access(file_path, os.R_OK):
        print(3)
        raise InvalidFile(file_path=file_path)
