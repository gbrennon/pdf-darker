import pytest
from src.pdf_darker.services.content_stream_service import ContentStreamService
from src.pdf_darker.core.models.config import ColorProcessingConfig

import pytest
from src.pdf_darker.services.content_stream_service import ContentStreamService
from src.pdf_darker.core.models.config import ColorProcessingConfig

class TestTestContentStreamService:
    def test_process_and_transform_identity(self, content_stream_service, color_processing_config):
        content = b"no color here"
        assert content_stream_service.process(content, color_processing_config) == content
        assert content_stream_service.transform(content, color_processing_config) == content

    def test_transform_handles_unicode_error(self, content_stream_service, color_processing_config):
        content = b"\xff\xfe\xfd"
        assert content_stream_service.transform(content, color_processing_config) == content

    def test_transform_changes_color(self, content_stream_service):
        config = ColorProcessingConfig(threshold=0.0, target=0.1)
        content = b"1 1 1 rg"
        out = content_stream_service.transform(content, config)
        assert out != content
        assert b"0.1000 0.1000 0.1000 rg" in out

    def test_transform_8bit_color(self, content_stream_service):
        config = ColorProcessingConfig(threshold=0.0, target=0.1)
        content = b"255 255 255 rg"
        out = content_stream_service.transform(content, config)
        # 255/255 = 1.0, so after threshold logic, target is 0.1, but output is int(0.1*255)=25
        assert b"25 25 25 rg" in out

    def test_transform_no_change_due_to_threshold(self, content_stream_service):
        config = ColorProcessingConfig(threshold=0.9, target=0.1)
        content = b"0.5 0.5 0.5 rg"
        out = content_stream_service.transform(content, config)
        # Should not change except for formatting
        assert out == b"0.5000 0.5000 0.5000 rg"

    def test_transform_no_change_due_to_max_color_diff(self, content_stream_service):
        config = ColorProcessingConfig(threshold=0.0, target=0.1, max_color_diff=0.0)
        content = b"1 0.9 1 rg"
        out = content_stream_service.transform(content, config)
        # Should not change except for formatting
        assert out == b"1.0000 0.9000 1.0000 rg"
