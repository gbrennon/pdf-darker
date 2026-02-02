"""PDF processing adapter implementation using Protocol pattern."""

from pathlib import Path
from typing import Union

import pikepdf

from ..core.models import ProcessingResult, ColorProcessingConfig
from ..core.ports import ContentProcessor

# Note: No explicit inheritance from PDFProcessor protocol
# Structural typing ensures compatibility


class PikePDFAdapter:
    """PDF processor using pikepdf library.
    
    Implements PDFProcessor protocol via structural typing:
    - No explicit inheritance required
    - Type checker verifies protocol compatibility
    - Dependencies typed as protocols, not implementations
    """

    def __init__(self, content_processor: ContentProcessor):
        """Initialize with content processor dependency.
        
        Args:
            content_processor: Protocol for content transformation
        """
        self._content_processor = content_processor

    def process(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        config: ColorProcessingConfig,
    ) -> ProcessingResult:
        """Process PDF file using pikepdf.
        
        Args:
            input_path: Path to input PDF file
            output_path: Path to output PDF file
            config: Processing configuration
            
        Returns:
            ProcessingResult with processing details
        """
        try:
            with pikepdf.open(input_path) as pdf:
                pages_processed = 0
                colors_changed = 0

                for page_num, page in enumerate(pdf.pages, 1):
                    try:
                        if '/Contents' in page:
                            contents = page.Contents

                            if isinstance(contents, pikepdf.Array):
                                for stream in contents:
                                    if hasattr(stream, 'read_bytes'):
                                        original = stream.read_bytes()
                                        modified = self._content_processor.process(original, config)
                                        if original != modified:
                                            colors_changed += 1
                                        stream.write(modified)
                            else:
                                if hasattr(contents, 'read_bytes'):
                                    original = contents.read_bytes()
                                    modified = self._content_processor.process(original, config)
                                    if original != modified:
                                        colors_changed += 1
                                    contents.write(modified)

                            pages_processed += 1

                    except Exception as e:
                        print(f"Warning: Could not process page {page_num}: {e}")
                        continue

                pdf.save(output_path)
                print(f"✓ Processed {pages_processed} pages")
                print(f"✓ Modified {colors_changed} color sections")
                print(f"✓ Saved to: {output_path}")

                return ProcessingResult(
                    pages_processed=pages_processed,
                    colors_changed=colors_changed,
                    success=True
                )

        except Exception as e:
            error_msg = f"Failed to process PDF: {e}"
            print(f"Error: {error_msg}")
            return ProcessingResult(
                pages_processed=0,
                colors_changed=0,
                success=False,
                error_message=error_msg
            )