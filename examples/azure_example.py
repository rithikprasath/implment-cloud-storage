"""Example usage of AzureClient."""

import os
from cloud_storage import AzureClient

# Initialize Azure client
azure = AzureClient(
    connection_string=os.getenv("AZURE_STORAGE_CONNECTION_STRING"),
)

# Or use account name and key
# azure = AzureClient(
#     account_name=os.getenv("AZURE_STORAGE_ACCOUNT_NAME"),
#     account_key=os.getenv("AZURE_STORAGE_ACCOUNT_KEY"),
# )

# Upload a file
container = os.getenv("AZURE_STORAGE_CONTAINER", "test-container")
azure.upload_file("local_file.txt", container, "uploads/file.txt")

# Download a file
azure.download_file(container, "uploads/file.txt", "downloaded_file.txt")

# List files
files = azure.list_files(container, prefix="uploads/")
for file in files:
    print(f"File: {file.name}, Size: {file.size} bytes")

# Get file URL
url = azure.get_file_url(container, "uploads/file.txt", expiration=3600)
print(f"SAS URL: {url}")

# Check if file exists
if azure.file_exists(container, "uploads/file.txt"):
    size = azure.get_file_size(container, "uploads/file.txt")
    print(f"File size: {size} bytes")

# Copy file
azure.copy_file(container, "uploads/file.txt", container, "backups/file.txt")

# Delete file
azure.delete_file(container, "uploads/file.txt")