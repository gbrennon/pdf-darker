"""PDF color correction service protocol interface.

This interface demonstrates Protocol-based design:
- Uses structural typing instead of nominal typing
- Implementations don't need explicit inheritance
- Enables duck typing with type safety
- More Pythonic than ABC inheritance
"""

from typing import Protocol
from pathlib import Path
from typing import Union

from ..models import ColorProcessingConfig, ProcessingResult


class PDFColorCorrector(Protocol):
    """Protocol for correcting PDF colors according to business rules.
    
    Follows Protocol pattern for structural typing:
    - Implementations match structure, not inheritance
    - More flexible than ABC-based nominal typing
    - Enables duck typing with static type checking
    """

    def correct_colors(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Correct colors in PDF according to business requirements.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to corrected PDF file
            config: Color correction configuration
            
        Returns:
            ProcessingResult with correction details
            
        Raises:
            FileNotFoundError: If input file doesn't exist
            ValueError: If color correction fails
        """
        ...