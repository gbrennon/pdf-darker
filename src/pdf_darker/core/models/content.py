"""Content processing enums and constants."""

from enum import Enum, IntEnum, StrEnum


class ColorScale(IntEnum):
    """Constants for converting between different color scales."""
    RGB_8BIT_MAX = 255
    RGB_NORMALIZED_MAX = 1
    SCALE_DETECTION_THRESHOLD = 1


class ContentEncoding(StrEnum):
    """Character encoding constants for PDF content processing."""
    PDF_CONTENT = 'latin-1'


class FormatPrecision(IntEnum):
    """Precision constants for number formatting."""
    RGB_DECIMAL_PLACES = 4