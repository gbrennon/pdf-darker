"""PDF Darker - Selective PDF color processing tool."""

import sys
from .core.models import ColorProcessingConfig, ProcessingResult
from .services import DIContainer
from .presentation import CLIPresenter

__version__ = "2.0.0"
__all__ = ["ColorProcessingConfig", "ProcessingResult", "DIContainer", "CLIPresenter"]


def main() -> int:
    """Main entry point for the CLI application."""
    container = DIContainer()
    cli_presenter = container.get_cli_presenter()
    return cli_presenter.run_cli(sys.argv[1:])
