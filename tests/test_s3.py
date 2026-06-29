"""Tests for S3 client."""

import pytest
from unittest.mock import Mock, patch, MagicMock
from cloud_storage.s3 import S3Client


@pytest.fixture
def s3_client():
    """Create S3 client with mocked boto3."""
    with patch("cloud_storage.s3.boto3"):
        return S3Client(
            access_key="test_key",
            secret_key="test_secret",
            region="us-east-1",
        )


def test_s3_client_initialization():
    """Test S3 client initialization."""
    with patch("cloud_storage.s3.boto3") as mock_boto3:
        client = S3Client(
            access_key="test_key",
            secret_key="test_secret",
            region="us-west-2",
        )

        assert client.region == "us-west-2"
        assert mock_boto3.client.called
        assert mock_boto3.resource.called


def test_s3_upload_file(s3_client):
    """Test S3 file upload."""
    s3_client.s3_client.upload_file = MagicMock(return_value=None)

    result = s3_client.upload_file(
        "local.txt",
        "test-bucket",
        "remote.txt",
    )

    assert result is True
    s3_client.s3_client.upload_file.assert_called_once()


def test_s3_download_file(s3_client):
    """Test S3 file download."""
    s3_client.s3_client.download_file = MagicMock(return_value=None)

    result = s3_client.download_file(
        "test-bucket",
        "remote.txt",
        "local.txt",
    )

    assert result is True
    s3_client.s3_client.download_file.assert_called_once()


def test_s3_file_exists(s3_client):
    """Test S3 file existence check."""
    s3_client.s3_client.head_object = MagicMock(return_value={"ContentLength": 1024})

    result = s3_client.file_exists("test-bucket", "test.txt")

    assert result is True


def test_s3_get_file_size(s3_client):
    """Test S3 get file size."""
    s3_client.s3_client.head_object = MagicMock(return_value={"ContentLength": 2048})

    size = s3_client.get_file_size("test-bucket", "test.txt")

    assert size == 2048