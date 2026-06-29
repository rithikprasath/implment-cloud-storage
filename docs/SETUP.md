# Setup Guide

## Installation

### From Source

```bash
git clone https://github.com/rithikprasath/implment-cloud-storage.git
cd implment-cloud-storage
pip install -e .
```

### With Development Dependencies

```bash
pip install -e ".[dev]"
```

## Provider Setup

### AWS S3

1. Create AWS credentials:
   - Go to [AWS IAM Console](https://console.aws.amazon.com/iam/)
   - Create a new user with S3 access
   - Generate access key and secret key

2. Set environment variables:
   ```bash
   export AWS_ACCESS_KEY_ID="your_access_key"
   export AWS_SECRET_ACCESS_KEY="your_secret_key"
   export AWS_REGION="us-east-1"
   ```

3. Initialize client:
   ```python
   from cloud_storage import S3Client
   
   s3 = S3Client(
       access_key=os.getenv("AWS_ACCESS_KEY_ID"),
       secret_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
       region=os.getenv("AWS_REGION")
   )
   ```

### Google Cloud Storage

1. Create Google Cloud project and credentials:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a service account
   - Download the JSON credentials file

2. Set environment variables:
   ```bash
   export GOOGLE_CLOUD_PROJECT="your_project_id"
   export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
   ```

3. Initialize client:
   ```python
   from cloud_storage import GCSClient
   
   gcs = GCSClient(
       project_id=os.getenv("GOOGLE_CLOUD_PROJECT"),
       credentials_path=os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
   )
   ```

### Azure Blob Storage

1. Create Azure Storage account:
   - Go to [Azure Portal](https://portal.azure.com/)
   - Create a new storage account
   - Copy the connection string or account name/key

2. Set environment variables:
   ```bash
   export AZURE_STORAGE_CONNECTION_STRING="your_connection_string"
   # Or
   export AZURE_STORAGE_ACCOUNT_NAME="account_name"
   export AZURE_STORAGE_ACCOUNT_KEY="account_key"
   ```

3. Initialize client:
   ```python
   from cloud_storage import AzureClient
   
   azure = AzureClient(
       connection_string=os.getenv("AZURE_STORAGE_CONNECTION_STRING")
   )
   ```

## Verify Installation

```bash
python -c "from cloud_storage import S3Client, GCSClient, AzureClient; print('Installation successful!')"
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=cloud_storage

# Run specific test file
pytest tests/test_s3.py
```

## Development Setup

1. Clone the repository
2. Install dev dependencies:
   ```bash
   pip install -r requirements-dev.txt
   ```

3. Set up git hooks (optional):
   ```bash
   pre-commit install
   ```

4. Run linting and formatting:
   ```bash
   make format
   make lint
   ```