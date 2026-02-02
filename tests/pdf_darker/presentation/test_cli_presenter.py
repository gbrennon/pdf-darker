import pytest
from src.pdf_darker.presentation.cli_presenter import CLIPresenter

class DummyPDFService:
    def correct_colors(self, input_file, output_file, config):
        class Result:
            success = True
        return Result()

def test_run_cli_success():
    presenter = CLIPresenter(DummyPDFService())
    args = ["in.pdf", "out.pdf", "0.9", "0.2"]
    assert presenter.run_cli(args) == 0

def test_run_cli_too_few_args():
    presenter = CLIPresenter(DummyPDFService())
    assert presenter.run_cli([]) == 1

def test_run_cli_value_error(monkeypatch):
    class FailingPDFService:
        def correct_colors(self, input_file, output_file, config):
            raise ValueError("bad input")
    presenter = CLIPresenter(FailingPDFService())
    args = ["in.pdf", "out.pdf", "0.9", "0.2"]
    assert presenter.run_cli(args) == 1
