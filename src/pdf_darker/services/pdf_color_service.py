"""PDF color correction service implementation using Protocol pattern."""

from pathlib import Path
from typing import Union

from ..core.models import ProcessingResult, ColorProcessingConfig
from ..core.ports import PDFProcessor, FileSystem

# Note: No explicit inheritance from PDFColorCorrector protocol
# Structural typing ensures compatibility


class PDFColorService:
    """Service for correcting PDF colors according to business rules.
    
    Implements PDFColorCorrector protocol via structural typing:
    - No explicit inheritance required
    - Dependencies typed as protocols, not implementations
    - Type checker verifies protocol compatibility
    """

    def __init__(
        self,
        pdf_processor: PDFProcessor,
        filesystem: FileSystem,
    ):
        """Initialize with dependencies injected via constructor.
        
        Args:
            pdf_processor: Protocol for PDF file processing
            filesystem: Protocol for filesystem operations
        """
        self._pdf_processor = pdf_processor
        self._filesystem = filesystem

    def correct_colors(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Correct colors in PDF according to business requirements.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to corrected PDF file
            config: Color correction configuration
            
        Returns:
            ProcessingResult with correction details
        """
        input_path = self._filesystem.to_path(input_path)
        output_path = self._filesystem.to_path(output_path)

        if not self._filesystem.exists(input_path):
            return ProcessingResult(
                pages_processed=0,
                colors_changed=0,
                success=False,
                error_message=f"Input file not found: {input_path}",
            )

        print(f"Processing: {input_path}")
        print(f"Threshold: {config.threshold} (only very light grays will be darkened)")
        print(f"Target: {config.target} (new darkness level)")
        print()

        return self._pdf_processor.process(input_path, output_path, config)