"""Custom exceptions for cloud storage client library."""


class CloudStorageException(Exception):
    """Base exception for cloud storage operations."""

    pass


class AuthenticationError(CloudStorageException):
    """Raised when authentication fails."""

    pass


class BucketError(CloudStorageException):
    """Raised when bucket-related operations fail."""

    pass


class FileNotFoundError(CloudStorageException):
    """Raised when file is not found."""

    pass


class UploadError(CloudStorageException):
    """Raised when file upload fails."""

    pass


class DownloadError(CloudStorageException):
    """Raised when file download fails."""

    pass


class DeleteError(CloudStorageException):
    """Raised when file deletion fails."""

    pass


class NetworkError(CloudStorageException):
    """Raised when network-related errors occur."""

    pass