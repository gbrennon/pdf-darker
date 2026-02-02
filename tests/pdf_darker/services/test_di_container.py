from src.pdf_darker.services.di_container import DIContainer

def test_get_cli_presenter_and_pdf_service():
    container = DIContainer()
    assert container.get_cli_presenter() is not None
    assert container.get_pdf_service() is not None
