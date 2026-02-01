"""Tests for PDFProcessorPort interface."""

import pytest
from pathlib import Path
from typing import Union
from src.pdf_darker.core.ports.pdf_processor import PDFProcessorPort
from src.pdf_darker.core.models import ColorProcessingConfig, ProcessingResult


class TestPDFProcessorPort:
    """Test cases for PDFProcessorPort interface."""

    def test_abstract_interface_cannot_be_instantiated(self):
        """Test that abstract interface cannot be instantiated directly."""
        # Arrange & Act & Assert
        with pytest.raises(TypeError):
            PDFProcessorPort()

    def test_abstract_method_signature_validation(self):
        """Test that abstract method has correct signature."""
        # Arrange & Act
        import inspect
        signature = inspect.signature(PDFProcessorPort.process_pdf)
        
        # Assert
        params = list(signature.parameters.keys())
        assert params == ['self', 'input_path', 'output_path', 'config']
        assert signature.return_annotation == ProcessingResult

    def test_concrete_implementation_must_implement_process_pdf(self):
        """Test that concrete implementation must implement process_pdf method."""
        # Arrange
        class ConcretePDFProcessor(PDFProcessorPort):
            def process_pdf(
                self,
                input_path: Union[str, Path],
                output_path: Union[str, Path],
                config: ColorProcessingConfig,
            ) -> ProcessingResult:
                return ProcessingResult(
                    pages_processed=1,
                    colors_changed=1,
                    success=True
                )

        # Act
        processor = ConcretePDFProcessor()
        result = processor.process_pdf("input.pdf", "output.pdf", ColorProcessingConfig())

        # Assert
        assert isinstance(result, ProcessingResult)
        assert result.success is True
        assert result.pages_processed == 1
        assert result.colors_changed == 1

    def test_abstract_method_raises_not_implemented_error(self):
        """Test that calling abstract method raises NotImplementedError."""
        # Arrange & Act & Assert
        # Since Python prevents instantiation of abstract classes,
        # we'll test this by directly calling the method from the abstract class
        with pytest.raises(NotImplementedError, match="Subclasses must implement process_pdf method"):
            PDFProcessorPort.process_pdf(None, "input.pdf", "output.pdf", ColorProcessingConfig())

    def test_incomplete_implementation_cannot_be_instantiated(self):
        """Test that incomplete implementation cannot be instantiated."""
        # Arrange
        class IncompletePDFProcessor(PDFProcessorPort):
            pass  # No implementation

        # Act & Assert
        with pytest.raises(TypeError):
            IncompletePDFProcessor()

    def test_incomplete_implementation_cannot_be_instantiated(self):
        """Test that incomplete implementation cannot be instantiated."""
        # Arrange
        class IncompletePDFProcessor(PDFProcessorPort):
            pass  # No implementation

        # Act & Assert
        with pytest.raises(TypeError):
            IncompletePDFProcessor()

    def test_parameter_type_annotations(self):
        """Test that parameter type annotations are correct."""
        # Arrange & Act
        import inspect
        from typing import get_type_hints
        
        # Assert parameter types
        hints = get_type_hints(PDFProcessorPort.process_pdf)
        assert hints['input_path'] == Union[str, Path]
        assert hints['output_path'] == Union[str, Path]
        assert hints['config'] == ColorProcessingConfig
        assert hints['return'] == ProcessingResult

    def test_docstring_exists(self):
        """Test that the method has proper documentation."""
        # Arrange & Act
        doc = PDFProcessorPort.process_pdf.__doc__
        
        # Assert
        assert doc is not None
        assert "Process a PDF file with the given configuration" in doc
        assert "Args:" in doc
        assert "Returns:" in doc