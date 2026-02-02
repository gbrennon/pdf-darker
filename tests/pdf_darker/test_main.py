"""Tests for CLI entry point."""

import sys
from unittest.mock import patch, Mock
import pytest

from pdf_darker import main, DIContainer


class TestMainEntryPoint:
    """Test cases for CLI entry point."""

    @patch('pdf_darker.DIContainer')
    def test_main_success(self, mock_container_class):
        """Test successful main execution."""
        # Arrange
        mock_container = Mock()
        mock_presenter = Mock()
        mock_presenter.run_cli.return_value = 0
        mock_container.get_cli_presenter.return_value = mock_presenter
        mock_container_class.return_value = mock_container
        test_args = ["input.pdf", "output.pdf"]

        # Act
        with patch.object(sys, 'argv', ['pdf-darker'] + test_args):
            result = main()

        # Assert
        assert result == 0
        mock_container_class.assert_called_once()
        mock_container.get_cli_presenter.assert_called_once()
        mock_presenter.run_cli.assert_called_once_with(test_args)

    @patch('pdf_darker.DIContainer')
    def test_main_failure(self, mock_container_class):
        """Test main execution with failure."""
        # Arrange
        mock_container = Mock()
        mock_presenter = Mock()
        mock_presenter.run_cli.return_value = 1
        mock_container.get_cli_presenter.return_value = mock_presenter
        mock_container_class.return_value = mock_container
        test_args = ["invalid.pdf"]

        # Act
        with patch.object(sys, 'argv', ['pdf-darker'] + test_args):
            result = main()

        # Assert
        assert result == 1
        mock_presenter.run_cli.assert_called_once_with(test_args)

    @patch('pdf_darker.DIContainer')
    def test_main_no_args(self, mock_container_class):
        """Test main execution with no arguments."""
        # Arrange
        mock_container = Mock()
        mock_presenter = Mock()
        mock_presenter.run_cli.return_value = 1
        mock_container.get_cli_presenter.return_value = mock_presenter
        mock_container_class.return_value = mock_container
        test_args = []

        # Act
        with patch.object(sys, 'argv', ['pdf-darker']):
            result = main()

        # Assert
        assert result == 1
        mock_presenter.run_cli.assert_called_once_with(test_args)

    def test_di_container_integration(self):
        """Test that DI container works in integration."""
        # Arrange & Act
        container = DIContainer()
        presenter = container.get_cli_presenter()
        
        # Assert
        assert container is not None
        assert presenter is not None
        assert hasattr(presenter, 'run_cli')