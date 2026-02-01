"""Tests for ProcessingResult model."""

from src.pdf_darker.core.models.result import ProcessingResult


class TestProcessingResult:
    """Test cases for ProcessingResult model."""

    def test_default_values(self):
        """Test that default values are set correctly."""
        # Arrange
        pages_processed = 5
        colors_changed = 10
        success = True

        # Act
        result = ProcessingResult(
            pages_processed=pages_processed,
            colors_changed=colors_changed,
            success=success
        )

        # Assert
        assert result.pages_processed == pages_processed
        assert result.colors_changed == colors_changed
        assert result.success == success
        assert result.error_message == ""  # Default value

    def test_with_error_message(self):
        """Test ProcessingResult with error message."""
        # Arrange
        pages_processed = 0
        colors_changed = 0
        success = False
        error_message = "File not found"

        # Act
        result = ProcessingResult(
            pages_processed=pages_processed,
            colors_changed=colors_changed,
            success=success,
            error_message=error_message
        )

        # Assert
        assert result.pages_processed == pages_processed
        assert result.colors_changed == colors_changed
        assert result.success == success
        assert result.error_message == error_message

    def test_success_case(self):
        """Test successful processing result."""
        # Arrange
        pages_processed = 15
        colors_changed = 25

        # Act
        result = ProcessingResult(
            pages_processed=pages_processed,
            colors_changed=colors_changed,
            success=True
        )

        # Assert
        assert result.pages_processed == pages_processed
        assert result.colors_changed == colors_changed
        assert result.success is True
        assert result.error_message == ""

    def test_failure_case(self):
        """Test failure processing result."""
        # Arrange
        error_message = "Invalid PDF format"

        # Act
        result = ProcessingResult(
            pages_processed=0,
            colors_changed=0,
            success=False,
            error_message=error_message
        )

        # Assert
        assert result.pages_processed == 0
        assert result.colors_changed == 0
        assert result.success is False
        assert result.error_message == error_message