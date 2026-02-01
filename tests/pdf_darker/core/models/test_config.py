"""Tests for ColorProcessingConfig model."""

import pytest

from src.pdf_darker.core.models.config import ColorProcessingConfig


class TestColorProcessingConfig:
    """Test cases for ColorProcessingConfig model."""

    def test_default_values(self):
        """Test that default values are set correctly."""
        # Arrange & Act
        config = ColorProcessingConfig()

        # Assert
        assert config.threshold == 0.80
        assert config.target == 0.25
        assert config.max_color_diff == 0.1

    def test_custom_values(self):
        """Test that custom values are set correctly."""
        # Arrange
        threshold = 0.85
        target = 0.30
        max_color_diff = 0.15

        # Act
        config = ColorProcessingConfig(
            threshold=threshold,
            target=target,
            max_color_diff=max_color_diff
        )

        # Assert
        assert config.threshold == threshold
        assert config.target == target
        assert config.max_color_diff == max_color_diff

    def test_threshold_validation_valid_values(self):
        """Test threshold validation with valid values."""
        # Arrange
        valid_thresholds = [0.0, 0.5, 1.0]

        for threshold in valid_thresholds:
            # Act & Assert (no exception should be raised)
            config = ColorProcessingConfig(threshold=threshold)
            assert config.threshold == threshold

    def test_threshold_validation_invalid_values(self):
        """Test threshold validation with invalid values."""
        # Arrange
        invalid_thresholds = [-0.1, 1.1, 2.0]

        for threshold in invalid_thresholds:
            # Act & Assert
            with pytest.raises(ValueError, match="Threshold must be between 0.0 and 1.0"):
                ColorProcessingConfig(threshold=threshold)

    def test_target_validation_valid_values(self):
        """Test target validation with valid values."""
        # Arrange
        valid_targets = [0.0, 0.5, 1.0]

        for target in valid_targets:
            # Act & Assert (no exception should be raised)
            config = ColorProcessingConfig(target=target)
            assert config.target == target

    def test_target_validation_invalid_values(self):
        """Test target validation with invalid values."""
        # Arrange
        invalid_targets = [-0.1, 1.1, 2.0]

        for target in invalid_targets:
            # Act & Assert
            with pytest.raises(ValueError, match="Target must be between 0.0 and 1.0"):
                ColorProcessingConfig(target=target)

    def test_max_color_diff_validation_valid_values(self):
        """Test max_color_diff validation with valid values."""
        # Arrange
        valid_diffs = [0.0, 0.5, 1.0]

        for max_diff in valid_diffs:
            # Act & Assert (no exception should be raised)
            config = ColorProcessingConfig(max_color_diff=max_diff)
            assert config.max_color_diff == max_diff

    def test_max_color_diff_validation_invalid_values(self):
        """Test max_color_diff validation with invalid values."""
        # Arrange
        invalid_diffs = [-0.1, 1.1, 2.0]

        for max_diff in invalid_diffs:
            # Act & Assert
            with pytest.raises(ValueError, match="Max color diff must be between 0.0 and 1.0"):
                ColorProcessingConfig(max_color_diff=max_diff)

    def test_all_parameters_validation_together(self):
        """Test validation when all parameters are set."""
        # Arrange
        threshold = 0.9
        target = 0.1
        max_color_diff = 0.05

        # Act
        config = ColorProcessingConfig(
            threshold=threshold,
            target=target,
            max_color_diff=max_color_diff
        )

        # Assert
        assert config.threshold == threshold
        assert config.target == target
        assert config.max_color_diff == max_color_diff