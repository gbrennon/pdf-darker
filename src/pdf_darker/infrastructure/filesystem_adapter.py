"""File system adapter implementation using Protocol pattern."""

from pathlib import Path
from typing import Union

# Note: No explicit inheritance from FileSystem protocol
# Structural typing ensures compatibility


class FileSystemAdapter:
    """Adapter for standard filesystem operations.
    
    Implements FileSystem protocol via structural typing:
    - No explicit inheritance required
    - Type checker verifies protocol compatibility
    - More Pythonic than inheritance-based approach
    """

    def exists(self, path: Union[str, Path]) -> bool:
        """Check if a file or directory exists.
        
        Args:
            path: Path to check
            
        Returns:
            True if path exists, False otherwise
        """
        return Path(path).exists()

    def to_path(self, path: Union[str, Path]) -> Path:
        """Convert string or Path to Path object.
        
        Args:
            path: Path-like object to convert
            
        Returns:
            Path object
        """
        return Path(path)