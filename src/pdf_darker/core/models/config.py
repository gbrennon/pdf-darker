"""Configuration model for PDF color processing."""

from dataclasses import dataclass
from enum import Enum
from typing import Protocol


class ColorRange(Enum):
    """Valid ranges for color processing parameters."""
    MIN_VALUE = 0.0
    MAX_VALUE = 1.0


class ColorDefaults(Enum):
    """Default values for PDF color processing operations."""
    LIGHTNESS_THRESHOLD = 0.80
    TARGET_DARKNESS = 0.25
    GRAY_TOLERANCE = 0.1


@dataclass
class ColorProcessingConfig:
    """Configuration for PDF color processing operations."""
    threshold: float = ColorDefaults.LIGHTNESS_THRESHOLD.value
    target: float = ColorDefaults.TARGET_DARKNESS.value
    max_color_diff: float = ColorDefaults.GRAY_TOLERANCE.value

    def __post_init__(self) -> None:
        """Validate configuration values using range constants."""
        if not ColorRange.MIN_VALUE.value <= self.threshold <= ColorRange.MAX_VALUE.value:
            raise ValueError(
                f"Threshold must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"
            )
        if not ColorRange.MIN_VALUE.value <= self.target <= ColorRange.MAX_VALUE.value:
            raise ValueError(
                f"Target must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"
            )
        if not ColorRange.MIN_VALUE.value <= self.max_color_diff <= ColorRange.MAX_VALUE.value:
            raise ValueError(
                f"Max color diff must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"
            )