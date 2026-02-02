import pytest
from src.pdf_darker.services.pdf_color_service import PDFColorService

class DummyPDFProcessor:
    def process(self, input_path, output_path, config):
        class Result:
            pages_processed = 1
            colors_changed = 1
            success = True
            error_message = None
        return Result()

class DummyFileSystem:
    def exists(self, path):
        return True
    def to_path(self, path):
        return path

def test_correct_colors_success():
    service = PDFColorService(DummyPDFProcessor(), DummyFileSystem())
    from src.pdf_darker.core.models.config import ColorProcessingConfig
    config = ColorProcessingConfig()
    result = service.correct_colors("in.pdf", "out.pdf", config)
    assert result.success

def test_correct_colors_file_not_found():
    class FSDummy(DummyFileSystem):
        def exists(self, path):
            return False
    service = PDFColorService(DummyPDFProcessor(), FSDummy())
    result = service.correct_colors("in.pdf", "out.pdf", None)
    assert not result.success
    assert "Input file not found" in result.error_message
