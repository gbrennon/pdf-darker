import pytest
import runpy
import sys
from unittest import mock

class TestTestMainEntry:
    def test_main_entry_point(self):
        # Patch sys.argv and main to check execution
        with mock.patch("src.pdf_darker.main", return_value=0) as main_mock:
            sys.modules["src.pdf_darker.main"] = main_mock
            with pytest.raises(SystemExit):
                runpy.run_module("src.pdf_darker.__main__", run_name="__main__")
            main_mock.assert_called()
