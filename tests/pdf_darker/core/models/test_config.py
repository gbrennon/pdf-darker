"""Tests for color processing configuration using enums."""

import pytest

from src.pdf_darker.core.models.config import ColorProcessingConfig, ColorDefaults, ColorRange


class TestColorProcessingConfig:
    """Test cases for ColorProcessingConfig model using enums."""

    def test_default_values(self):
        """Test that default values match enum constants."""
        config = ColorProcessingConfig()

        assert config.threshold == ColorDefaults.LIGHTNESS_THRESHOLD.value
        assert config.target == ColorDefaults.TARGET_DARKNESS.value
        assert config.max_color_diff == ColorDefaults.GRAY_TOLERANCE.value

    def test_custom_values(self):
        """Test that custom values are set correctly."""
        threshold = 0.85
        target = 0.30
        max_color_diff = 0.15

        config = ColorProcessingConfig(
            threshold=threshold,
            target=target,
            max_color_diff=max_color_diff
        )

        assert config.threshold == threshold
        assert config.target == target
        assert config.max_color_diff == max_color_diff

    def test_threshold_validation_valid_values(self):
        """Test threshold validation with valid values using range constants."""
        valid_thresholds = [
            ColorRange.MIN_VALUE.value,
            0.5,
            ColorRange.MAX_VALUE.value
        ]

        for threshold in valid_thresholds:
            config = ColorProcessingConfig(threshold=threshold)
            assert config.threshold == threshold

    def test_threshold_validation_invalid_values(self):
        """Test threshold validation with invalid values outside valid ranges."""
        invalid_thresholds = [
            ColorRange.MIN_VALUE.value - 0.1,
            ColorRange.MAX_VALUE.value + 0.1,
            2.0
        ]

        for threshold in invalid_thresholds:
            with pytest.raises(ValueError, match=f"Threshold must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"):
                ColorProcessingConfig(threshold=threshold)

    def test_target_validation_valid_values(self):
        """Test target validation with valid values using range constants."""
        valid_targets = [
            ColorRange.MIN_VALUE.value,
            0.5,
            ColorRange.MAX_VALUE.value
        ]

        for target in valid_targets:
            config = ColorProcessingConfig(target=target)
            assert config.target == target

    def test_target_validation_invalid_values(self):
        """Test target validation with invalid values outside valid ranges."""
        invalid_targets = [
            ColorRange.MIN_VALUE.value - 0.1,
            ColorRange.MAX_VALUE.value + 0.1,
            2.0
        ]

        for target in invalid_targets:
            with pytest.raises(ValueError, match=f"Target must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"):
                ColorProcessingConfig(target=target)

    def test_max_color_diff_validation_valid_values(self):
        """Test max_color_diff validation with valid values using range constants."""
        valid_diffs = [
            ColorRange.MIN_VALUE.value,
            0.5,
            ColorRange.MAX_VALUE.value
        ]

        for max_diff in valid_diffs:
            config = ColorProcessingConfig(max_color_diff=max_diff)
            assert config.max_color_diff == max_diff

    def test_max_color_diff_validation_invalid_values(self):
        """Test max_color_diff validation with invalid values outside valid ranges."""
        invalid_diffs = [
            ColorRange.MIN_VALUE.value - 0.1,
            ColorRange.MAX_VALUE.value + 0.1,
            2.0
        ]

        for max_diff in invalid_diffs:
            with pytest.raises(ValueError, match=f"Max color diff must be between {ColorRange.MIN_VALUE.value} and {ColorRange.MAX_VALUE.value}"):
                ColorProcessingConfig(max_color_diff=max_diff)

    def test_all_parameters_validation_together(self):
        """Test validation when all parameters are set."""
        threshold = 0.9
        target = 0.1
        max_color_diff = 0.05

        config = ColorProcessingConfig(
            threshold=threshold,
            target=target,
            max_color_diff=max_color_diff
        )

        assert config.threshold == threshold
        assert config.target == target
        assert config.max_color_diff == max_color_diff