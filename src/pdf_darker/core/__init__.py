"""Core domain for PDF processing."""

from .models import ColorProcessingConfig, ProcessingResult
from .ports import PDFProcessorPort, ContentStreamProcessorPort, FileSystemPort

__all__ = [
    "ColorProcessingConfig",
    "ProcessingResult", 
    "PDFProcessorPort",
    "ContentStreamProcessorPort",
    "FileSystemPort",
]