"""Example usage of S3Client."""

import os
from cloud_storage import S3Client

# Initialize S3 client
s3 = S3Client(
    access_key=os.getenv("AWS_ACCESS_KEY_ID"),
    secret_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region=os.getenv("AWS_REGION", "us-east-1"),
)

# Upload a file
bucket = os.getenv("AWS_S3_BUCKET", "test-bucket")
s3.upload_file("local_file.txt", bucket, "uploads/file.txt")

# Download a file
s3.download_file(bucket, "uploads/file.txt", "downloaded_file.txt")

# List files
files = s3.list_files(bucket, prefix="uploads/")
for file in files:
    print(f"File: {file.name}, Size: {file.size} bytes")

# Get file URL
url = s3.get_file_url(bucket, "uploads/file.txt", expiration=3600)
print(f"Presigned URL: {url}")

# Check if file exists
if s3.file_exists(bucket, "uploads/file.txt"):
    size = s3.get_file_size(bucket, "uploads/file.txt")
    print(f"File size: {size} bytes")

# Copy file
s3.copy_file(bucket, "uploads/file.txt", bucket, "backups/file.txt")

# Delete file
s3.delete_file(bucket, "uploads/file.txt")