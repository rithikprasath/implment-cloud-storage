"""AWS S3 client implementation."""

import logging
from typing import List, Optional, Dict, Any

import boto3
from botocore.exceptions import ClientError, BotoCoreError

from cloud_storage.base import BaseStorageClient, StorageObject

logger = logging.getLogger(__name__)


class S3Client(BaseStorageClient):
    """AWS S3 storage client."""

    def __init__(
        self,
        access_key: str,
        secret_key: str,
        region: str = "us-east-1",
        endpoint_url: Optional[str] = None,
    ):
        """
        Initialize S3 client.

        Args:
            access_key: AWS access key ID
            secret_key: AWS secret access key
            region: AWS region
            endpoint_url: Optional custom endpoint URL (for S3-compatible services)
        """
        self.region = region
        self.s3_client = boto3.client(
            "s3",
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
            endpoint_url=endpoint_url,
        )
        self.s3_resource = boto3.resource(
            "s3",
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
            endpoint_url=endpoint_url,
        )

    def upload_file(
        self,
        local_path: str,
        bucket: str,
        remote_path: str,
        metadata: Optional[Dict[str, str]] = None,
    ) -> bool:
        """Upload a file to S3."""
        try:
            extra_args = {}
            if metadata:
                extra_args["Metadata"] = metadata

            self.s3_client.upload_file(
                local_path,
                bucket,
                remote_path,
                ExtraArgs=extra_args,
            )
            logger.info(f"Successfully uploaded {local_path} to s3://{bucket}/{remote_path}")
            return True
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to upload file: {e}")
            return False

    def download_file(
        self, bucket: str, remote_path: str, local_path: str
    ) -> bool:
        """Download a file from S3."""
        try:
            self.s3_client.download_file(bucket, remote_path, local_path)
            logger.info(f"Successfully downloaded s3://{bucket}/{remote_path} to {local_path}")
            return True
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to download file: {e}")
            return False

    def delete_file(self, bucket: str, remote_path: str) -> bool:
        """Delete a file from S3."""
        try:
            self.s3_client.delete_object(Bucket=bucket, Key=remote_path)
            logger.info(f"Successfully deleted s3://{bucket}/{remote_path}")
            return True
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to delete file: {e}")
            return False

    def list_files(
        self, bucket: str, prefix: str = "", recursive: bool = False
    ) -> List[StorageObject]:
        """List files in S3 bucket."""
        try:
            objects = []
            paginator = self.s3_client.get_paginator("list_objects_v2")

            pages = paginator.paginate(
                Bucket=bucket,
                Prefix=prefix,
                Delimiter="" if recursive else "/",
            )

            for page in pages:
                if "Contents" in page:
                    for obj in page["Contents"]:
                        storage_obj = StorageObject(
                            name=obj["Key"],
                            size=obj["Size"],
                            last_modified=str(obj["LastModified"]),
                        )
                        objects.append(storage_obj)

            logger.info(f"Listed {len(objects)} files in s3://{bucket}/{prefix}")
            return objects
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to list files: {e}")
            return []

    def file_exists(self, bucket: str, remote_path: str) -> bool:
        """Check if file exists in S3."""
        try:
            self.s3_client.head_object(Bucket=bucket, Key=remote_path)
            return True
        except ClientError as e:
            if e.response["Error"]["Code"] == "404":
                return False
            logger.error(f"Error checking file existence: {e}")
            return False

    def get_file_size(self, bucket: str, remote_path: str) -> int:
        """Get file size from S3."""
        try:
            response = self.s3_client.head_object(Bucket=bucket, Key=remote_path)
            return response["ContentLength"]
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to get file size: {e}")
            return -1

    def get_file_url(
        self, bucket: str, remote_path: str, expiration: int = 3600
    ) -> str:
        """Generate presigned URL for S3 file."""
        try:
            url = self.s3_client.generate_presigned_url(
                "get_object",
                Params={"Bucket": bucket, "Key": remote_path},
                ExpiresIn=expiration,
            )
            logger.info(f"Generated presigned URL for s3://{bucket}/{remote_path}")
            return url
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to generate presigned URL: {e}")
            return ""

    def copy_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Copy file between S3 locations."""
        try:
            copy_source = {"Bucket": source_bucket, "Key": source_path}
            self.s3_client.copy_object(
                CopySource=copy_source,
                Bucket=dest_bucket,
                Key=dest_path,
            )
            logger.info(
                f"Successfully copied s3://{source_bucket}/{source_path} to "
                f"s3://{dest_bucket}/{dest_path}"
            )
            return True
        except (ClientError, BotoCoreError) as e:
            logger.error(f"Failed to copy file: {e}")
            return False

    def move_file(
        self,
        source_bucket: str,
        source_path: str,
        dest_bucket: str,
        dest_path: str,
    ) -> bool:
        """Move file between S3 locations."""
        if self.copy_file(source_bucket, source_path, dest_bucket, dest_path):
            return self.delete_file(source_bucket, source_path)
        return False