"""PDF processor protocol interface.

This interface demonstrates Protocol-based design:
- Uses structural typing instead of nominal typing
- Implementations don't need explicit inheritance
- Enables duck typing with type safety
- More Pythonic than ABC inheritance
"""

from typing import Protocol
from pathlib import Path
from typing import Union

from ..models import ProcessingResult, ColorProcessingConfig


class PDFProcessor(Protocol):
    """Protocol for transforming PDF files.
    
    Follows Protocol pattern for structural typing:
    - Implementations match structure, not inheritance
    - More flexible than ABC-based nominal typing
    - Enables duck typing with static type checking
    """

    def process(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Process a PDF file according to configuration.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to output PDF file
            config: Processing configuration parameters
            
        Returns:
            ProcessingResult with operation details
            
        Raises:
            FileNotFoundError: If input file doesn't exist
            ValueError: If processing fails
        """
        ...