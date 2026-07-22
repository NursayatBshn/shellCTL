class ShellCtlError(Exception):
    """Base shellCTL exception."""


class ShellNotFoundError(ShellCtlError):
    """Raised when a shell is not found."""


class MetadataError(ShellCtlError):
    """Raised when shell metadata is invalid."""


class PathAlreadyExistsError(ShellCtlError):
    """Raised when a target path already exists."""