"""PDF processor port interface."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Union

from ..models import ProcessingResult, ColorProcessingConfig


class PDFProcessorPort(ABC):
    """Interface for PDF processing operations."""

    @abstractmethod
    def process_pdf(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Process a PDF file with the given configuration.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to output PDF file  
            config: Color processing configuration
            
        Returns:
            ProcessingResult with operation details
        """
        raise NotImplementedError("Subclasses must implement process_pdf method")