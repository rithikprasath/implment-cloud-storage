# Cloud Storage Client Library

A Python client library for interacting with multiple cloud storage providers (AWS S3, Google Cloud Storage, Azure Blob Storage) with a unified interface.

## Features

- **Unified API** - Single interface for multiple cloud providers
- **Multi-Provider Support** - AWS S3, Google Cloud Storage, Azure Blob Storage
- **Async Support** - Async/await support for I/O operations
- **Error Handling** - Consistent error handling across providers
- **Type Hints** - Full type hints for better IDE support
- **Retry Logic** - Built-in retry mechanisms for transient failures

## Installation

```bash
pip install cloud-storage-client
```

## Quick Start

```python
from cloud_storage import S3Client, GCSClient, AzureClient

# AWS S3
s3 = S3Client(
    access_key="YOUR_ACCESS_KEY",
    secret_key="YOUR_SECRET_KEY",
    region="us-east-1"
)

# Upload a file
s3.upload_file("local_path.txt", "bucket-name", "remote_path.txt")

# Download a file
s3.download_file("bucket-name", "remote_path.txt", "local_path.txt")

# List files
files = s3.list_files("bucket-name", prefix="documents/")

# Delete a file
s3.delete_file("bucket-name", "remote_path.txt")
```

## Documentation

See the [docs](./docs) directory for detailed documentation and examples.

## License

MIT