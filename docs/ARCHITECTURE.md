# Architecture

## Overview

The Cloud Storage Client Library is designed with a modular architecture that provides a unified interface for interacting with multiple cloud storage providers.

## Design Patterns

### Abstract Base Class Pattern

All provider-specific implementations inherit from `BaseStorageClient`, which defines the common interface. This ensures consistency across different providers and allows users to switch between providers with minimal code changes.

```
BaseStorageClient (abstract)
├── S3Client
├── GCSClient
└── AzureClient
```

### Provider-Specific Implementations

Each provider has its own module:

- **S3Client**: Uses AWS boto3 SDK
- **GCSClient**: Uses Google Cloud Storage SDK
- **AzureClient**: Uses Azure Storage SDK

## Module Structure

```
cloud_storage/
├── __init__.py          # Package exports
├── base.py              # Abstract base class
├── s3.py                # AWS S3 implementation
├── gcs.py               # Google Cloud Storage implementation
├── azure.py             # Azure Blob Storage implementation
└── exceptions.py        # Custom exceptions
```

## Key Components

### StorageObject

A dataclass that represents a cloud storage object with metadata:

```python
@dataclass
class StorageObject:
    name: str
    size: int
    last_modified: Optional[str] = None
    metadata: Dict[str, Any] = None
```

### BaseStorageClient Interface

Defines the following methods that all providers must implement:

- `upload_file()` - Upload a file to cloud storage
- `download_file()` - Download a file from cloud storage
- `delete_file()` - Delete a file from cloud storage
- `list_files()` - List files in a bucket/container
- `file_exists()` - Check file existence
- `get_file_size()` - Get file size
- `get_file_url()` - Generate presigned/temporary URLs
- `copy_file()` - Copy files between locations
- `move_file()` - Move files between locations

## Error Handling

Each provider handles errors from its underlying SDK and logs them appropriately. Methods return:

- Boolean for operations that succeed/fail (upload, download, delete, etc.)
- List for operations that return collections (list_files)
- Int for operations that return metrics (get_file_size)
- String for operations that return URLs (get_file_url)

## Configuration

Each provider has different configuration requirements:

- **S3Client**: Access key, secret key, region
- **GCSClient**: Project ID, credentials path
- **AzureClient**: Connection string or account name/key

Configuration should be loaded from environment variables or configuration files, never hardcoded.

## Future Enhancements

- Async/await support
- Streaming uploads/downloads for large files
- Multipart uploads
- Object metadata and tagging
- Event notifications
- Lifecycle policies