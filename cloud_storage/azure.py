"""Azure Blob Storage client implementation."""

import logging
from typing import List, Optional, Dict, Any

from azure.storage.blob import BlobServiceClient, generate_blob_sas, BlobSasPermissions
from azure.core.exceptions import AzureError

from cloud_storage.base import BaseStorageClient, StorageObject

logger = logging.getLogger(__name__)


class AzureClient(BaseStorageClient):
    """Azure Blob Storage client."""

    def __init__(
        self,
        connection_string: Optional[str] = None,
        account_name: Optional[str] = None,
        account_key: Optional[str] = None,
    ):
        """
        Initialize Azure Blob Storage client.

        Args:
            connection_string: Azure Storage connection string
            account_name: Azure Storage account name
            account_key: Azure Storage account key
        """
        try:
            if connection_string:
                self.client = BlobServiceClient.from_connection_string(connection_string)
                self.account_name = None
                self.account_key = None
            elif account_name and account_key:
                self.client = BlobServiceClient(
                    account_url=f"https://{account_name}.blob.core.windows.net",
                    credential=account_key,
                )
                self.account_name = account_name
                self.account_key = account_key
            else:
                raise ValueError(
                    "Either connection_string or (account_name, account_key) must be provided"
                )
        except (AzureError, Exception) as e:
            logger.error(f"Failed to initialize Azure client: {e}")
            raise

    def upload_file(
        self,
        local_path: str,
        bucket: str,
        remote_path: str,
        metadata: Optional[Dict[str, str]] = None,
    ) -> bool:
        """Upload a file to Azure Blob Storage."""
        try:
            container_client = self.client.get_container_client(bucket)
            blob_client = container_client.get_blob_client(remote_path)

            with open(local_path, "rb") as data:
                blob_client.upload_blob(data, overwrite=True)

            if metadata:
                blob_client.set_blob_metadata(metadata)

            logger.info(
                f"Successfully uploaded {local_path} to "
                f"azure://{bucket}/{remote_path}"
            )
            return True
        except (AzureError, Exception) as e:
            logger.error(f"Failed to upload file: {e}")
            return False

    def download_file(
        self, bucket: str, remote_path: str, local_path: str
    ) -> bool:
        """Download a file from Azure Blob Storage."""
        try:
            container_client = self.client.get_container_client(bucket)
            blob_client = container_client.get_blob_client(remote_path)

            with open(local_path, "wb") as file_stream:
                download_stream = blob_client.download_blob()
                file_stream.write(download_stream.readall())

            logger.info(
                f"Successfully downloaded azure://{bucket}/{remote_path} to {local_path}"
            )
            return True
        except (AzureError, Exception) as e:
            logger.error(f"Failed to download file: {e}")
            return False

    def delete_file(self, bucket: str, remote_path: str) -> bool:
        """Delete a file from Azure Blob Storage."""
        try:
            container_client = self.client.get_container_client(bucket)
            blob_client = container_client.get_blob_client(remote_path)
            blob_client.delete_blob()
            logger.info(f"Successfully deleted azure://{bucket}/{remote_path}")
            return True
        except (AzureError, Exception) as e:
            logger.error(f"Failed to delete file: {e}")
            return False

    def list_files(
        self, bucket: str, prefix: str = "", recursive: bool = False
    ) -> List[StorageObject]:
        """List files in Azure Blob Storage container."""
        try:
            container_client = self.client.get_container_client(bucket)
            objects = []

            blobs = container_client.list_blobs(name_starts_with=prefix)

            for blob in blobs:
                # Skip if not recursive and blob contains directory separator
                if not recursive and prefix and "/" in blob.name[len(prefix):]:
                    continue

                storage_obj = StorageObject(
                    name=blob.name,
                    size=blob.size,
                    last_modified=str(blob.last_modified),
                )
                objects.append(storage_obj)

            logger.info(f"Listed {len(objects)} files in azure://{bucket}/{prefix}")
            return objects
        except (AzureError, Exception) as e:
            logger.error(f"Failed to list files: {e}")
            return []

    def file_exists(self, bucket: str, remote_path: str) -> bool:
        """Check if file exists in Azure Blob Storage."""
        try:
            container_client = self.client.get_container_client(bucket)
            blob_client = container_client.get_blob_client(remote_path)
            return blob_client.exists()
        except (AzureError, Exception) as e:
            logger.error(f"Error checking file existence: {e}")
            return False

    def get_file_size(self, bucket: str, remote_path: str) -> int:
        """Get file size from Azure Blob Storage."""
        try:
            container_client = self.client.get_container_client(bucket)
            blob_client = container_client.get_blob_client(remote_path)
            properties = blob_client.get_blob_properties()
            return properties.size
        except (AzureError, Exception) as e:
            logger.error(f"Failed to get file size: {e}")
            return -1

    def get_file_url(
        self, bucket: str, remote_path: str, expiration: int = 3600
    ) -> str:
        """Generate SAS URL for Azure Blob Storage file."""
        try:
            if not self.account_name or not self.account_key:
                logger.error("Account name and key required for SAS URL generation")
                return ""

            sas_token = generate_blob_sas(
                account_name=self.account_name,
                container_name=bucket,
                blob_name=remote_path,
                account_key=self.account_key,
                permission=BlobSasPermissions(read=True),
                expiry_minutes=expiration // 60,
            )
            url = (
                f"https://{self.account_name}.blob.core.windows.net/"
                f"{bucket}/{remote_path}?{sas_token}"
            )
            logger.info(f"Generated SAS URL for azure://{bucket}/{remote_path}")
            return url
        except (AzureError, Exception) as e:
            logger.error(f"Failed to generate SAS URL: {e}")
            return ""

    def copy_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Copy file between Azure Blob Storage locations."""
        try:
            source_container = self.client.get_container_client(source_bucket)
            source_blob = source_container.get_blob_client(source_path)
            source_url = source_blob.url

            dest_container = self.client.get_container_client(dest_bucket)
            dest_blob = dest_container.get_blob_client(dest_path)
            dest_blob.start_copy_from_url(source_url)

            logger.info(
                f"Successfully copied azure://{source_bucket}/{source_path} to "
                f"azure://{dest_bucket}/{dest_path}"
            )
            return True
        except (AzureError, Exception) as e:
            logger.error(f"Failed to copy file: {e}")
            return False

    def move_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Move file between Azure Blob Storage locations."""
        if self.copy_file(source_bucket, source_path, dest_bucket, dest_path):
            return self.delete_file(source_bucket, source_path)
        return False