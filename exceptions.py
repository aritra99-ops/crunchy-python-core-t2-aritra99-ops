"""Custom exceptions for the file organizer."""


class OrganizerError(Exception):
    """Base exception for file organizer errors."""


class FolderNotFoundError(OrganizerError):
    """Raised when the target folder does not exist."""


class InvalidFolderError(OrganizerError):
    """Raised when the target path is not a folder."""


class ConfigurationError(OrganizerError):
    """Raised when the configuration is missing or invalid."""


class FileMoveError(OrganizerError):
    """Raised when a file cannot be moved."""
