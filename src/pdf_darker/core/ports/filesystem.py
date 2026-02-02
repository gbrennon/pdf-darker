"""Filesystem operations protocol interface.

This interface demonstrates Protocol-based design:
- Uses structural typing instead of nominal typing
- Implementations don't need explicit inheritance
- Enables duck typing with type safety
- More Pythonic than ABC inheritance
"""

from typing import Protocol
from pathlib import Path
from typing import Union


class FileSystem(Protocol):
    """Protocol for filesystem operations.
    
    Follows Protocol pattern for structural typing:
    - Implementations match structure, not inheritance
    - More flexible than ABC-based nominal typing
    - Enables duck typing with static type checking
    """

    def exists(self, path: Union[str, Path]) -> bool:
        """Check if a file or directory exists.
        
        Args:
            path: Path to check
            
        Returns:
            True if path exists, False otherwise
        """
        ...

    def to_path(self, path: Union[str, Path]) -> Path:
        """Convert string or Path to Path object.
        
        Args:
            path: Path-like object to convert
            
        Returns:
            Path object
        """
        ...