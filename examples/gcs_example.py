"""Example usage of GCSClient."""

import os
from cloud_storage import GCSClient

# Initialize GCS client
gcs = GCSClient(
    project_id=os.getenv("GOOGLE_CLOUD_PROJECT"),
    credentials_path=os.getenv("GOOGLE_APPLICATION_CREDENTIALS"),
)

# Upload a file
bucket = os.getenv("GCS_BUCKET", "test-bucket")
gcs.upload_file("local_file.txt", bucket, "uploads/file.txt")

# Download a file
gcs.download_file(bucket, "uploads/file.txt", "downloaded_file.txt")

# List files
files = gcs.list_files(bucket, prefix="uploads/")
for file in files:
    print(f"File: {file.name}, Size: {file.size} bytes")

# Get file URL
url = gcs.get_file_url(bucket, "uploads/file.txt", expiration=3600)
print(f"Signed URL: {url}")

# Check if file exists
if gcs.file_exists(bucket, "uploads/file.txt"):
    size = gcs.get_file_size(bucket, "uploads/file.txt")
    print(f"File size: {size} bytes")

# Copy file
gcs.copy_file(bucket, "uploads/file.txt", bucket, "backups/file.txt")

# Delete file
gcs.delete_file(bucket, "uploads/file.txt")