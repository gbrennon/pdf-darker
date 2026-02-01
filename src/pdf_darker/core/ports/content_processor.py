"""Content stream processor port interface."""

from abc import ABC, abstractmethod

from ..models import ColorProcessingConfig


class ContentStreamProcessorPort(ABC):
    """Interface for processing PDF content streams."""

    @abstractmethod
    def process_stream(self, content_stream: bytes, config: ColorProcessingConfig) -> bytes:
        """Process a PDF content stream with the given configuration.
        
        Args:
            content_stream: PDF content stream bytes
            config: Color processing configuration
            
        Returns:
            Modified content stream bytes
        """
        raise NotImplementedError("Subclasses must implement process_stream method")