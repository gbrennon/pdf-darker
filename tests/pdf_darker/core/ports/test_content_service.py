"""Tests for ContentServicePort abstract methods."""

import pytest

from pdf_darker.core.ports import ContentServicePort
from pdf_darker.core.models import ColorProcessingConfig


class ConcreteContentService(ContentServicePort):
    """Concrete implementation for testing."""
    
    def process_content_stream(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Test implementation."""
        raise NotImplementedError("Test implementation")


class TestContentServicePort:
    """Test ContentServicePort interface."""

    def test_process_content_stream_not_implemented(self):
        """Test that process_content_stream raises NotImplementedError."""
        # Arrange
        service = ConcreteContentService()
        config = ColorProcessingConfig()
        
        # Act & Assert
        with pytest.raises(NotImplementedError):
            service.process_content_stream(b"test content", config)

    def test_abstract_method_exists(self):
        """Test that abstract method exists and is properly defined."""
        # Arrange & Act & Assert
        assert hasattr(ContentServicePort, 'process_content_stream')
        assert ContentServicePort.process_content_stream.__isabstractmethod__