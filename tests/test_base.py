"""Tests for base storage client."""

import pytest
from cloud_storage.base import BaseStorageClient, StorageObject


def test_storage_object_creation():
    """Test StorageObject dataclass creation."""
    obj = StorageObject(
        name="test.txt",
        size=1024,
        last_modified="2024-01-01T00:00:00Z",
        metadata={"key": "value"},
    )

    assert obj.name == "test.txt"
    assert obj.size == 1024
    assert obj.last_modified == "2024-01-01T00:00:00Z"
    assert obj.metadata == {"key": "value"}


def test_base_client_is_abstract():
    """Test that BaseStorageClient cannot be instantiated."""
    with pytest.raises(TypeError):
        BaseStorageClient()