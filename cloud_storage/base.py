"""Base class for cloud storage clients."""

from abc import ABC, abstractmethod
from typing import List, Optional, BinaryIO, Dict, Any
from dataclasses import dataclass


@dataclass
class StorageObject:
    """Represents a cloud storage object."""

    name: str
    size: int
    last_modified: Optional[str] = None
    metadata: Dict[str, Any] = None


class BaseStorageClient(ABC):
    """Abstract base class for cloud storage clients."""

    @abstractmethod
    def upload_file(
        self,
        local_path: str,
        bucket: str,
        remote_path: str,
        metadata: Optional[Dict[str, str]] = None,
    ) -> bool:
        """
        Upload a file to cloud storage.

        Args:
            local_path: Path to local file
            bucket: Bucket/container name
            remote_path: Remote path in storage
            metadata: Optional metadata key-value pairs

        Returns:
            True if upload successful, False otherwise
        """
        pass

    @abstractmethod
    def download_file(
        self, bucket: str, remote_path: str, local_path: str
    ) -> bool:
        """
        Download a file from cloud storage.

        Args:
            bucket: Bucket/container name
            remote_path: Remote path in storage
            local_path: Path to save locally

        Returns:
            True if download successful, False otherwise
        """
        pass

    @abstractmethod
    def delete_file(self, bucket: str, remote_path: str) -> bool:
        """
        Delete a file from cloud storage.

        Args:
            bucket: Bucket/container name
            remote_path: Remote path in storage

        Returns:
            True if deletion successful, False otherwise
        """
        pass

    @abstractmethod
    def list_files(
        self, bucket: str, prefix: str = "", recursive: bool = False
    ) -> List[StorageObject]:
        """
        List files in cloud storage.

        Args:
            bucket: Bucket/container name
            prefix: Filter by prefix/folder
            recursive: If True, list all files recursively

        Returns:
            List of StorageObject instances
        """
        pass

    @abstractmethod
    def file_exists(self, bucket: str, remote_path: str) -> bool:
        """
        Check if a file exists in cloud storage.

        Args:
            bucket: Bucket/container name
            remote_path: Remote path in storage

        Returns:
            True if file exists, False otherwise
        """
        pass

    @abstractmethod
    def get_file_size(self, bucket: str, remote_path: str) -> int:
        """
        Get the size of a file in cloud storage.

        Args:
            bucket: Bucket/container name
            remote_path: Remote path in storage

        Returns:
            File size in bytes
        """
        pass

    @abstractmethod
    def get_file_url(
        self, bucket: str, remote_path: str, expiration: int = 3600
    ) -> str:
        """
        Get a presigned/temporary URL for a file.

        Args:
            bucket: Bucket/container name
            remote_path: Remote path in storage
            expiration: URL expiration time in seconds

        Returns:
            Presigned URL string
        """
        pass

    @abstractmethod
    def copy_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """
        Copy a file between locations.

        Args:
            source_bucket: Source bucket name
            source_path: Source file path
            dest_bucket: Destination bucket name
            dest_path: Destination file path

        Returns:
            True if copy successful, False otherwise
        """
        pass

    @abstractmethod
    def move_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """
        Move a file between locations.

        Args:
            source_bucket: Source bucket name
            source_path: Source file path
            dest_bucket: Destination bucket name
            dest_path: Destination file path

        Returns:
            True if move successful, False otherwise
        """
        pass