"""Load configuration settings for the file organizer."""

import configparser
from pathlib import Path
from exceptions import ConfigurationError


def load_config(config_path):
    """Read file categories and settings from an INI file."""
    config = configparser.ConfigParser()
    config.optionxform = str

    config_path = Path(config_path)

    try:
        if not config.read(config_path):
            raise ConfigurationError(
                f"Configuration file not found: {config_path}"
            )

        categories = {}

        for category, extensions in config["Categories"].items():
            categories[category] = {
                ext.strip().lower()
                for ext in extensions.split(",")
            }

        default_category = config["Settings"]["default_category"]

        return categories, default_category

    except (configparser.Error, KeyError, OSError) as error:
        raise ConfigurationError(
            f"Invalid configuration: {error}"
        ) from error
