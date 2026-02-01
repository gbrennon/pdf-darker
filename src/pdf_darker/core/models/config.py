"""Configuration model for PDF color processing."""

from dataclasses import dataclass


@dataclass
class ColorProcessingConfig:
    """Configuration for PDF color processing."""
    threshold: float = 0.80
    target: float = 0.25
    max_color_diff: float = 0.1

    def __post_init__(self) -> None:
        """Validate configuration values."""
        if not 0.0 <= self.threshold <= 1.0:
            raise ValueError("Threshold must be between 0.0 and 1.0")
        if not 0.0 <= self.target <= 1.0:
            raise ValueError("Target must be between 0.0 and 1.0")
        if not 0.0 <= self.max_color_diff <= 1.0:
            raise ValueError("Max color diff must be between 0.0 and 1.0")