"""File system port interface."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Union


class FileSystemPort(ABC):
    """Interface for file system operations."""

    @abstractmethod
    def exists(self, path: Union[str, Path]) -> bool:
        """Check if a file exists.
        
        Args:
            path: File path to check
            
        Returns:
            True if file exists, False otherwise
        """
        raise NotImplementedError("Subclasses must implement exists method")

    @abstractmethod
    def to_path(self, path: Union[str, Path]) -> Path:
        """Convert string or Path to Path object.
        
        Args:
            path: String or Path object
            
        Returns:
            Path object
        """
        raise NotImplementedError("Subclasses must implement to_path method")