"""Core domain layer following SOLID principles.

This module contains the domain models and port interfaces that define
the core business logic and abstractions for the application.
"""

from .models import ColorProcessingConfig, ProcessingResult
from .ports import ContentProcessor, PDFProcessor, FileSystem, ContentTransformer, PDFColorCorrector

__all__ = [
    "ColorProcessingConfig",
    "ProcessingResult",
    "ContentProcessor",
    "PDFProcessor", 
    "FileSystem",
    "ContentTransformer",
    "PDFColorCorrector",
]