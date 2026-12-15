"""Core file organization functionality."""

import logging
from pathlib import Path

from exceptions import (
    FolderNotFoundError,
    InvalidFolderError,
    FileMoveError,
    ConfigurationError,
)

logger = logging.getLogger(__name__)


def get_category(file_path, categories, default_category):
    """Return the category based on the file extension."""
    extension = file_path.suffix.lower()

    for category, extensions in categories.items():
        if extension in extensions:
            return category

    return default_category


def get_unique_destination(destination):
    """Generate a destination without overwriting files."""
    counter = 1
    new_destination = destination

    while new_destination.exists() or new_destination.is_symlink():
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )
        new_destination = destination.with_name(new_name)
        counter += 1

    return new_destination


def organize_folder(folder_path, categories,
                    default_category, apply_changes=False):
    """Preview or perform file organization."""
    folder_path = Path(folder_path).expanduser()

    if not folder_path.exists():
        raise FolderNotFoundError(
            f"Folder does not exist: {folder_path}"
        )

    if not folder_path.is_dir():
        raise InvalidFolderError(
            f"Not a folder: {folder_path}"
        )

    files = [
        item for item in folder_path.iterdir()
        if item.is_file()
        and not item.is_symlink()
        and not item.name.startswith(".")
    ]

    if not files:
        logger.warning("No files found to organize.")
        return 0

    moved_count = 0

    for file_path in files:
        category = get_category(
            file_path, categories, default_category
        )

        if (not category or category in (".", "..")
                or Path(category).name != category):
            raise ConfigurationError(
                f"Invalid category: {category}"
            )

        category_folder = folder_path / category

        if category_folder.is_symlink():
            raise FileMoveError(
                f"Unsafe destination: {category_folder}"
            )

        destination = get_unique_destination(
            category_folder / file_path.name
        )

        logger.debug("Processing: %s", file_path.name)

        try:
            if apply_changes:
                category_folder.mkdir(exist_ok=True)
                file_path.rename(destination)
                logger.info("Moved: %s -> %s",
                            file_path.name, destination)
            else:
                logger.info("Would move: %s -> %s",
                            file_path.name, destination)

            moved_count += 1

        except OSError as error:
            raise FileMoveError(
                f"Cannot move {file_path.name}: {error}"
            ) from error

    return moved_count
