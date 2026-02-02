"""Tests for filesystem adapter infrastructure."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../..'))

import pytest
from pathlib import Path
from unittest.mock import patch

from src.pdf_darker.infrastructure.filesystem_adapter import FileSystemAdapter


class TestFileSystemAdapter:
    """Test cases for FileSystemAdapter infrastructure."""

    def test_filesystem_adapter_initialization(self):
        """Test FileSystemAdapter can be initialized."""
        adapter = FileSystemAdapter()
        assert adapter is not None

    def test_exists_with_string_path(self):
        """Test exists with string path."""
        adapter = FileSystemAdapter()
        
        with patch("pathlib.Path.exists") as mock_exists:
            mock_exists.return_value = True
            
            result = adapter.exists("test_file.txt")
            
            assert result is True

    def test_to_path_with_string(self):
        """Test to_path converts string to Path."""
        adapter = FileSystemAdapter()
        
        result = adapter.to_path("test_file.txt")
        
        assert isinstance(result, Path)
        assert str(result) == "test_file.txt"
