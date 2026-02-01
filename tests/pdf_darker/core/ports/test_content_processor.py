"""Tests for ContentStreamProcessorPort interface."""

import pytest
from src.pdf_darker.core.ports.content_processor import ContentStreamProcessorPort
from src.pdf_darker.core.models.config import ColorProcessingConfig


class TestContentStreamProcessorPort:
    """Test cases for ContentStreamProcessorPort interface."""

    def test_abstract_interface_cannot_be_instantiated(self):
        """Test that abstract interface cannot be instantiated directly."""
        # Arrange & Act & Assert
        with pytest.raises(TypeError):
            ContentStreamProcessorPort()

    def test_abstract_method_raises_not_implemented_error(self):
        """Test that calling abstract method raises NotImplementedError."""
        # Arrange
        # Since Python prevents instantiation of abstract classes,
        # we'll test this by directly calling the method from the abstract class
        from src.pdf_darker.core.models.config import ColorProcessingConfig
        
        # Act & Assert
        with pytest.raises(NotImplementedError, match="Subclasses must implement process_stream method"):
            ContentStreamProcessorPort.process_stream(None, b"test", ColorProcessingConfig())

    def test_concrete_implementation_must_implement_process_stream(self):
        """Test that concrete implementation must implement process_stream method."""
        # Arrange
        class ConcreteProcessor(ContentStreamProcessorPort):
            def process_stream(self, content_stream: bytes, config: ColorProcessingConfig) -> bytes:
                return content_stream

        # Act
        processor = ConcreteProcessor()
        result = processor.process_stream(b"test", ColorProcessingConfig())

        # Assert
        assert result == b"test"

    def test_interface_signature_validation(self):
        """Test that process_stream method has correct signature."""
        # Arrange & Act
        import inspect
        signature = inspect.signature(ContentStreamProcessorPort.process_stream)
        
        # Assert
        params = list(signature.parameters.keys())
        assert params == ['self', 'content_stream', 'config']
        assert signature.return_annotation == bytes