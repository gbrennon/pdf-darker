import pytest
from src.pdf_darker.infrastructure.pdf_adapter import PikePDFAdapter
from src.pdf_darker.services.content_stream_service import ContentStreamService
from src.pdf_darker.core.models.config import ColorProcessingConfig

class DummyContentProcessor:
    def process(self, content, config):
        return content

@pytest.fixture
def dummy_content_processor():
    return DummyContentProcessor()

@pytest.fixture
def pikepdf_adapter(dummy_content_processor):
    return PikePDFAdapter(dummy_content_processor)

@pytest.fixture
def content_stream_service():
    return ContentStreamService()

@pytest.fixture
def color_processing_config():
    return ColorProcessingConfig()
