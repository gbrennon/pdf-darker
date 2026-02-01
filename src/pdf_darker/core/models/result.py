"""Result model for PDF processing operations."""

from dataclasses import dataclass


@dataclass
class ProcessingResult:
    """Result of PDF processing operation."""
    pages_processed: int
    colors_changed: int
    success: bool
    error_message: str = ""