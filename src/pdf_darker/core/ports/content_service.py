"""Port for content stream processing service."""

from abc import ABC, abstractmethod

from ..models import ColorProcessingConfig


class ContentServicePort(ABC):
    """Port interface for content stream processing service."""

    @abstractmethod
    def process_content_stream(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Process content stream to darken light grays.
        
        Args:
            content: Raw content stream bytes
            config: Color processing configuration
            
        Returns:
            Processed content stream bytes
            
        Raises:
            ValueError: If processing fails
        """
        raise NotImplementedError