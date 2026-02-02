import pytest
from unittest import mock
from src.pdf_darker.infrastructure.pdf_adapter import PikePDFAdapter
from src.pdf_darker.core.models.result import ProcessingResult

class TestTestPdfAdapter:
    def test_process_handles_exception(self, pikepdf_adapter, tmp_path, color_processing_config):
        result = pikepdf_adapter.process("nonexistent.pdf", tmp_path / "out.pdf", color_processing_config)
        assert not result.success
        assert "Failed to process PDF" in result.error_message

    def test_process_success(self, dummy_content_processor, color_processing_config, tmp_path):
        with mock.patch("src.pdf_darker.infrastructure.pdf_adapter.pikepdf.open") as mock_open:
            mock_pdf = mock.MagicMock()
            # Simulate a page with /Contents as a pikepdf.Array
            mock_stream = mock.MagicMock()
            mock_stream.read_bytes.return_value = b"data"
            mock_stream.write = mock.MagicMock()
            mock_array = [mock_stream]
            mock_page = mock.MagicMock()
            mock_page.__contains__.side_effect = lambda k: k == '/Contents'
            mock_page.Contents = mock_array
            mock_pdf.pages = [mock_page]
            mock_open.return_value.__enter__.return_value = mock_pdf
            mock_pdf.save = mock.MagicMock()
            result = PikePDFAdapter(dummy_content_processor).process("in.pdf", tmp_path / "out.pdf", color_processing_config)
            assert isinstance(result, ProcessingResult)
            assert result.success
            mock_pdf.save.assert_called()

    def test_process_contents_not_array(self, dummy_content_processor, color_processing_config, tmp_path):
        with mock.patch("src.pdf_darker.infrastructure.pdf_adapter.pikepdf.open") as mock_open:
            mock_pdf = mock.MagicMock()
            # Simulate a page with /Contents as a single stream
            mock_stream = mock.MagicMock()
            mock_stream.read_bytes.return_value = b"data"
            mock_stream.write = mock.MagicMock()
            mock_page = mock.MagicMock()
            mock_page.__contains__.side_effect = lambda k: k == '/Contents'
            mock_page.Contents = mock_stream
            mock_pdf.pages = [mock_page]
            mock_open.return_value.__enter__.return_value = mock_pdf
            mock_pdf.save = mock.MagicMock()
            result = PikePDFAdapter(dummy_content_processor).process("in.pdf", tmp_path / "out.pdf", color_processing_config)
            assert isinstance(result, ProcessingResult)
            assert result.success
            mock_pdf.save.assert_called()

    def test_process_no_contents(self, dummy_content_processor, color_processing_config, tmp_path):
        with mock.patch("src.pdf_darker.infrastructure.pdf_adapter.pikepdf.open") as mock_open:
            mock_pdf = mock.MagicMock()
            # Simulate a page without /Contents
            mock_page = mock.MagicMock()
            mock_page.__contains__.side_effect = lambda k: False
            mock_pdf.pages = [mock_page]
            mock_open.return_value.__enter__.return_value = mock_pdf
            mock_pdf.save = mock.MagicMock()
            result = PikePDFAdapter(dummy_content_processor).process("in.pdf", tmp_path / "out.pdf", color_processing_config)
            assert isinstance(result, ProcessingResult)
            assert result.success
            mock_pdf.save.assert_called()


    def test_process_page_exception(self, dummy_content_processor, color_processing_config, tmp_path):
        with mock.patch("src.pdf_darker.infrastructure.pdf_adapter.pikepdf.open") as mock_open:
            mock_pdf = mock.MagicMock()
            # Simulate a page that raises an exception
            mock_page = {"/Contents": mock.MagicMock()}
            def raise_exc(*a, **kw):
                raise Exception("fail")
            mock_page["/Contents"].read_bytes.side_effect = raise_exc
            mock_pdf.pages = [mock_page]
            mock_open.return_value.__enter__.return_value = mock_pdf
            mock_pdf.save = mock.MagicMock()
            result = PikePDFAdapter(dummy_content_processor).process("in.pdf", tmp_path / "out.pdf", color_processing_config)
            assert result.success
            mock_pdf.save.assert_called()
