"""Command-line interface for the file organizer."""

import argparse
import logging
from pathlib import Path

from config import load_config
from organizer import organize_folder
from exceptions import OrganizerError


def main():
    """Parse arguments and run the file organizer."""
    parser = argparse.ArgumentParser(
        description="Organize files into folders by file type."
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to organize"
    )

    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files (default)"
    )

    mode.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files into category folders"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed debug logging"
    )

    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).resolve().with_name("config.ini"),
        help="Path to a custom INI configuration file"
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    logger = logging.getLogger(__name__)

    try:
        categories, default_category = load_config(args.config)

        count = organize_folder(
            args.folder,
            categories,
            default_category,
            apply_changes=args.apply
        )

        if args.apply:
            logger.info("Done! Organized %d file(s).", count)
        else:
            logger.info("Dry run complete: %d file(s).", count)
            logger.info("No files were changed.")

        return 0

    except (OrganizerError, OSError) as error:
        logger.error("%s", error)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
