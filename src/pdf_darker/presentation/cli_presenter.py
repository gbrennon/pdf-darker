"""CLI presenter implementation using Protocol pattern."""

from pathlib import Path
from typing import Union

from ..core.models import ColorProcessingConfig
from ..core.models.cli import ExitStatus, ArgumentPosition, ArgumentRequirement
from ..core.models.config import ColorDefaults
from ..core.ports import PDFColorCorrector


class CLIPresenter:
    """Presenter for Command Line Interface interactions."""

    def __init__(self, pdf_service: PDFColorCorrector):
        """Initialize CLI presenter with business service dependency.
        
        Args:
            pdf_service: Protocol for PDF color correction
        """
        self._pdf_service = pdf_service

    def run_cli(self, args: list[str]) -> int:
        """Run the CLI application with given arguments.
        
        Args:
            args: Command line arguments (excluding script name)
            
        Returns:
            Exit code (0 for success, 1 for error)
        """
        if len(args) < ArgumentRequirement.MINIMUM_ARGS:
            self._print_usage()
            return ExitStatus.ERROR

        input_file = args[ArgumentPosition.INPUT_FILE]
        output_file = (
            args[ArgumentPosition.OUTPUT_FILE] 
            if len(args) > ArgumentPosition.OUTPUT_FILE 
            else input_file.replace('.pdf', '_fixed.pdf')
        )
        threshold = (
            float(args[ArgumentPosition.THRESHOLD]) 
            if len(args) > ArgumentPosition.THRESHOLD 
            else ColorDefaults.LIGHTNESS_THRESHOLD.value
        )
        target = (
            float(args[ArgumentPosition.TARGET]) 
            if len(args) > ArgumentPosition.TARGET 
            else ColorDefaults.TARGET_DARKNESS.value
        )

        try:
            config = ColorProcessingConfig(threshold=threshold, target=target)
            result = self._pdf_service.correct_colors(input_file, output_file, config)
            return ExitStatus.SUCCESS if result.success else ExitStatus.ERROR
        except ValueError as e:
            print(f"Error: {e}")
            return ExitStatus.ERROR

    def _print_usage(self) -> None:
        """Print CLI usage information."""
        print("PDF Color Fixer v2 - Selective thumb button darkening")
        print()
        print("Usage: fix_pdf_selective.py input.pdf [output.pdf] [threshold] [target]")
        print()
        print("Examples:")
        print("  fix_pdf_selective.py layout.pdf")
        print("  fix_pdf_selective.py layout.pdf dark.pdf")
        print("  fix_pdf_selective.py layout.pdf dark.pdf 0.85 0.20")
        print()
        print("Parameters:")
        print(f"  threshold: Only darken grays lighter than this (default: {ColorDefaults.LIGHTNESS_THRESHOLD.value})")
        print("             Higher = more selective (0.85-0.90 for only thumb buttons)")
        print(f"  target: New darkness value (default: {ColorDefaults.TARGET_DARKNESS.value})")
        print("          Lower = darker (0.15-0.30 recommended)")