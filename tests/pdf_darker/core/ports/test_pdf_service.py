"""Tests for PDFServicePort abstract methods."""

import pytest
from pathlib import Path

from pdf_darker.core.ports import PDFServicePort
from pdf_darker.core.models import ColorProcessingConfig, ProcessingResult


class ConcretePDFService(PDFServicePort):
    """Concrete implementation for testing."""
    
    def fix_pdf_colors(self, input_path, output_path, config):
        """Test implementation."""
        raise NotImplementedError("Test implementation")


class TestPDFServicePort:
    """Test PDFServicePort interface."""

    def test_fix_pdf_colors_not_implemented(self):
        """Test that fix_pdf_colors raises NotImplementedError."""
        # Arrange
        service = ConcretePDFService()
        config = ColorProcessingConfig()
        
        # Act & Assert
        with pytest.raises(NotImplementedError):
            service.fix_pdf_colors("input.pdf", "output.pdf", config)

    def test_abstract_method_exists(self):
        """Test that abstract method exists and is properly defined."""
        # Arrange & Act & Assert
        assert hasattr(PDFServicePort, 'fix_pdf_colors')
        assert PDFServicePort.fix_pdf_colors.__isabstractmethod__