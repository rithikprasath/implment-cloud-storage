"""Cloud Storage Client Library - Unified interface for cloud storage providers."""

from cloud_storage.base import BaseStorageClient
from cloud_storage.s3 import S3Client
from cloud_storage.gcs import GCSClient
from cloud_storage.azure import AzureClient

__version__ = "0.1.0"
__all__ = [
    "BaseStorageClient",
    "S3Client",
    "GCSClient",
    "AzureClient",
]