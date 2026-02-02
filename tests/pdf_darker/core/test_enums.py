"""Tests for application enums."""

import pytest

from src.pdf_darker.core.models.cli import ExitStatus, ArgumentPosition, ArgumentRequirement
from src.pdf_darker.core.models.config import ColorDefaults, ColorRange
from src.pdf_darker.core.models.content import ColorScale, ContentEncoding, FormatPrecision


class TestExitStatus:
    """Test exit status enum."""

    def test_exit_status_values(self):
        """Verify exit status have standard Unix values."""
        assert ExitStatus.SUCCESS == 0
        assert ExitStatus.ERROR == 1


class TestArgumentPosition:
    """Test CLI argument position enum."""

    def test_argument_positions(self):
        """Verify argument positions are sequential."""
        assert ArgumentPosition.INPUT_FILE == 0
        assert ArgumentPosition.OUTPUT_FILE == 1
        assert ArgumentPosition.THRESHOLD == 2
        assert ArgumentPosition.TARGET == 3


class TestArgumentRequirement:
    """Test CLI argument requirement enum."""

    def test_minimum_required_args(self):
        """Verify minimum required arguments is reasonable."""
        assert ArgumentRequirement.MINIMUM_ARGS == 1
        assert ArgumentRequirement.MINIMUM_ARGS > ArgumentPosition.INPUT_FILE


class TestColorDefaults:
    """Test color processing default enum."""

    def test_default_values_are_valid_ranges(self):
        """Verify default values are within valid color ranges."""
        assert 0.0 <= ColorDefaults.LIGHTNESS_THRESHOLD.value <= 1.0
        assert 0.0 <= ColorDefaults.TARGET_DARKNESS.value <= 1.0
        assert 0.0 <= ColorDefaults.GRAY_TOLERANCE.value <= 1.0

    def test_default_values_are_reasonable(self):
        """Verify default values make sense for PDF processing."""
        assert ColorDefaults.LIGHTNESS_THRESHOLD.value > 0.5
        assert ColorDefaults.TARGET_DARKNESS.value < 0.5
        assert ColorDefaults.GRAY_TOLERANCE.value < 0.2


class TestColorRange:
    """Test color range enum."""

    def test_color_ranges_standard_rgb(self):
        """Verify color ranges match standard RGB (0.0-1.0)."""
        assert ColorRange.MIN_VALUE.value == 0.0
        assert ColorRange.MAX_VALUE.value == 1.0


class TestColorScale:
    """Test color scale enum."""

    def test_rgb_scale_constants(self):
        """Verify RGB scale constants are correct."""
        assert ColorScale.RGB_8BIT_MAX == 255
        assert ColorScale.RGB_NORMALIZED_MAX == 1
        assert ColorScale.SCALE_DETECTION_THRESHOLD == 1

    def test_scale_detection_logic(self):
        """Verify scale detection threshold makes sense."""
        test_8bit_value = 127
        assert test_8bit_value > ColorScale.SCALE_DETECTION_THRESHOLD
        
        test_normalized_value = 0.5
        assert test_normalized_value <= ColorScale.SCALE_DETECTION_THRESHOLD


class TestContentEncoding:
    """Test content encoding enum."""

    def test_pdf_content_encoding(self):
        """Verify PDF content encoding is correct."""
        assert ContentEncoding.PDF_CONTENT == 'latin-1'

    def test_encoding_can_handle_bytes(self):
        """Verify latin-1 can encode any byte value."""
        test_bytes = bytes(range(256))
        decoded = test_bytes.decode(ContentEncoding.PDF_CONTENT)
        re_encoded = decoded.encode(ContentEncoding.PDF_CONTENT)
        assert test_bytes == re_encoded


class TestFormatPrecision:
    """Test formatting precision enum."""

    def test_rgb_decimal_places(self):
        """Verify RGB decimal places is reasonable."""
        assert FormatPrecision.RGB_DECIMAL_PLACES >= 2
        assert FormatPrecision.RGB_DECIMAL_PLACES <= 6

    def test_formatting_works(self):
        """Verify format precision works with f-strings."""
        test_value = 0.123456789
        formatted = f"{test_value:.{FormatPrecision.RGB_DECIMAL_PLACES}f}"
        
        decimal_part = formatted.split('.')[1]
        assert len(decimal_part) == FormatPrecision.RGB_DECIMAL_PLACES


class TestEnumIntegration:
    """Test that enums work well together."""

    def test_defaults_within_ranges(self):
        """Verify all default values are within their respective ranges."""
        assert ColorRange.MIN_VALUE.value <= ColorDefaults.LIGHTNESS_THRESHOLD.value <= ColorRange.MAX_VALUE.value
        assert ColorRange.MIN_VALUE.value <= ColorDefaults.TARGET_DARKNESS.value <= ColorRange.MAX_VALUE.value
        assert ColorRange.MIN_VALUE.value <= ColorDefaults.GRAY_TOLERANCE.value <= ColorRange.MAX_VALUE.value