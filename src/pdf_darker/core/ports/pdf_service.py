"""Port for PDF color processing service."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Union

from ..models import ColorProcessingConfig, ProcessingResult


class PDFServicePort(ABC):
    """Port interface for PDF color processing service."""

    @abstractmethod
    def fix_pdf_colors(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Fix PDF colors by darkening light grays.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to output PDF file  
            config: Color processing configuration
            
        Returns:
            ProcessingResult with operation details
            
        Raises:
            FileNotFoundError: If input file doesn't exist
            ValueError: If processing fails
        """
        raise NotImplementedError