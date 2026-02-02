"""Protocol interfaces following structural typing pattern.

This module demonstrates Protocol-based interface design:
- Structural typing instead of nominal typing
- No explicit inheritance required from implementations
- Duck typing with static type safety
- More Pythonic than ABC-based inheritance

Protocol Pattern Benefits:
- Implementations don't need to inherit from interfaces
- Type checker verifies structural compatibility
- More flexible and Pythonic approach
- Supports gradual typing
"""

from .content_processor import ContentProcessor
from .pdf_processor import PDFProcessor
from .filesystem import FileSystem
from .content_service import ContentTransformer
from .pdf_service import PDFColorCorrector

__all__ = [
    'ContentProcessor',
    'PDFProcessor', 
    'FileSystem',
    'ContentTransformer',
    'PDFColorCorrector',
]