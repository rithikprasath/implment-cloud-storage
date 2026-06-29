"""Google Cloud Storage client implementation."""

import logging
from typing import List, Optional, Dict, Any

from google.cloud import storage
from google.auth.exceptions import GoogleAuthError
from google.api_core.exceptions import GoogleAPICallError

from cloud_storage.base import BaseStorageClient, StorageObject

logger = logging.getLogger(__name__)


class GCSClient(BaseStorageClient):
    """Google Cloud Storage client."""

    def __init__(self, credentials_path: Optional[str] = None, project_id: Optional[str] = None):
        """
        Initialize GCS client.

        Args:
            credentials_path: Path to Google Cloud credentials JSON file
            project_id: Google Cloud project ID
        """
        try:
            if credentials_path:
                self.client = storage.Client.from_service_account_json(credentials_path)
            else:
                self.client = storage.Client(project=project_id)
        except (GoogleAuthError, Exception) as e:
            logger.error(f"Failed to initialize GCS client: {e}")
            raise

    def upload_file(
        self,
        local_path: str,
        bucket: str,
        remote_path: str,
        metadata: Optional[Dict[str, str]] = None,
    ) -> bool:
        """Upload a file to GCS."""
        try:
            bucket_obj = self.client.bucket(bucket)
            blob = bucket_obj.blob(remote_path)

            if metadata:
                blob.metadata = metadata

            blob.upload_from_filename(local_path)
            logger.info(f"Successfully uploaded {local_path} to gs://{bucket}/{remote_path}")
            return True
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to upload file: {e}")
            return False

    def download_file(
        self, bucket: str, remote_path: str, local_path: str
    ) -> bool:
        """Download a file from GCS."""
        try:
            bucket_obj = self.client.bucket(bucket)
            blob = bucket_obj.blob(remote_path)
            blob.download_to_filename(local_path)
            logger.info(f"Successfully downloaded gs://{bucket}/{remote_path} to {local_path}")
            return True
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to download file: {e}")
            return False

    def delete_file(self, bucket: str, remote_path: str) -> bool:
        """Delete a file from GCS."""
        try:
            bucket_obj = self.client.bucket(bucket)
            bucket_obj.delete_blob(remote_path)
            logger.info(f"Successfully deleted gs://{bucket}/{remote_path}")
            return True
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to delete file: {e}")
            return False

    def list_files(
        self, bucket: str, prefix: str = "", recursive: bool = False
    ) -> List[StorageObject]:
        """List files in GCS bucket."""
        try:
            bucket_obj = self.client.bucket(bucket)
            objects = []

            delimiter = None if recursive else "/"
            blobs = bucket_obj.list_blobs(prefix=prefix, delimiter=delimiter)

            for blob in blobs:
                storage_obj = StorageObject(
                    name=blob.name,
                    size=blob.size,
                    last_modified=str(blob.updated),
                )
                objects.append(storage_obj)

            logger.info(f"Listed {len(objects)} files in gs://{bucket}/{prefix}")
            return objects
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to list files: {e}")
            return []

    def file_exists(self, bucket: str, remote_path: str) -> bool:
        """Check if file exists in GCS."""
        try:
            bucket_obj = self.client.bucket(bucket)
            blob = bucket_obj.blob(remote_path)
            return blob.exists()
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Error checking file existence: {e}")
            return False

    def get_file_size(self, bucket: str, remote_path: str) -> int:
        """Get file size from GCS."""
        try:
            bucket_obj = self.client.bucket(bucket)
            blob = bucket_obj.blob(remote_path)
            blob.reload()
            return blob.size
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to get file size: {e}")
            return -1

    def get_file_url(
        self, bucket: str, remote_path: str, expiration: int = 3600
    ) -> str:
        """Generate presigned URL for GCS file."""
        try:
            bucket_obj = self.client.bucket(bucket)
            blob = bucket_obj.blob(remote_path)
            url = blob.generate_signed_url(version="v4", expiration=expiration)
            logger.info(f"Generated presigned URL for gs://{bucket}/{remote_path}")
            return url
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to generate presigned URL: {e}")
            return ""

    def copy_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Copy file between GCS locations."""
        try:
            source_bucket_obj = self.client.bucket(source_bucket)
            dest_bucket_obj = self.client.bucket(dest_bucket)

            source_blob = source_bucket_obj.blob(source_path)
            source_bucket_obj.copy_blob(source_blob, dest_bucket_obj, dest_path)

            logger.info(
                f"Successfully copied gs://{source_bucket}/{source_path} to "
                f"gs://{dest_bucket}/{dest_path}"
            )
            return True
        except (GoogleAPICallError, Exception) as e:
            logger.error(f"Failed to copy file: {e}")
            return False

    def move_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Move file between GCS locations."""
        if self.copy_file(source_bucket, source_path, dest_bucket, dest_path):
            return self.delete_file(source_bucket, source_path)
        return False