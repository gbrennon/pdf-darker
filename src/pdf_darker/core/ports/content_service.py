"""Content processing service protocol interface.

This interface demonstrates Protocol-based design:
- Uses structural typing instead of nominal typing
- Implementations don't need explicit inheritance
- Enables duck typing with type safety
- More Pythonic than ABC inheritance
"""

from typing import Protocol

from ..models import ColorProcessingConfig


class ContentTransformer(Protocol):
    """Protocol for transforming content according to business rules.
    
    Follows Protocol pattern for structural typing:
    - Implementations match structure, not inheritance
    - More flexible than ABC-based nominal typing
    - Enables duck typing with static type checking
    """

    def transform(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Transform content according to business configuration.
        
        Args:
            content: Raw content to transform
            config: Business transformation rules
            
        Returns:
            Transformed content
            
        Raises:
            ValueError: If transformation cannot be completed
        """
        ...