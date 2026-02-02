"""Content stream processor protocol interface.

This interface demonstrates Protocol-based design:
- Uses structural typing instead of nominal typing
- Implementations don't need explicit inheritance
- Enables duck typing with type safety
- More Pythonic than ABC inheritance
"""

from typing import Protocol

from ..models import ColorProcessingConfig


class ContentProcessor(Protocol):
    """Protocol for transforming PDF content streams.
    
    Follows Protocol pattern for structural typing:
    - Implementations match structure, not inheritance
    - More flexible than ABC-based nominal typing
    - Enables duck typing with static type checking
    """

    def process(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Process content bytes according to configuration.
        
        Args:
            content: Raw content bytes to process
            config: Processing configuration parameters
            
        Returns:
            Processed content bytes
            
        Raises:
            ValueError: If content cannot be processed
        """
        ...