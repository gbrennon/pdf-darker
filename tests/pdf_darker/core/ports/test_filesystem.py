"""Tests for FileSystemPort interface."""

import pytest
from pathlib import Path
from typing import Union
from src.pdf_darker.core.ports.filesystem import FileSystemPort


class TestFileSystemPort:
    """Test cases for FileSystemPort interface."""

    def test_abstract_interface_cannot_be_instantiated(self):
        """Test that abstract interface cannot be instantiated directly."""
        # Arrange & Act & Assert
        with pytest.raises(TypeError):
            FileSystemPort()

    def test_abstract_methods_signature_validation(self):
        """Test that abstract methods have correct signatures."""
        # Arrange & Act
        import inspect
        
        # Assert exists method signature
        exists_sig = inspect.signature(FileSystemPort.exists)
        exists_params = list(exists_sig.parameters.keys())
        assert exists_params == ['self', 'path']
        assert exists_sig.return_annotation == bool
        
        # Assert to_path method signature
        to_path_sig = inspect.signature(FileSystemPort.to_path)
        to_path_params = list(to_path_sig.parameters.keys())
        assert to_path_params == ['self', 'path']
        assert to_path_sig.return_annotation == Path

    def test_concrete_implementation_must_implement_all_methods(self):
        """Test that concrete implementation must implement all abstract methods."""
        # Arrange
        class ConcreteFileSystem(FileSystemPort):
            def exists(self, path: Union[str, Path]) -> bool:
                return True
                
            def to_path(self, path: Union[str, Path]) -> Path:
                return Path(path)

        # Act
        fs = ConcreteFileSystem()
        exists_result = fs.exists("test.txt")
        path_result = fs.to_path("test.txt")

        # Assert
        assert exists_result is True
        assert isinstance(path_result, Path)
        assert str(path_result) == "test.txt"

    def test_abstract_methods_raise_not_implemented_error(self):
        """Test that calling abstract methods raise NotImplementedError."""
        # Arrange & Act & Assert
        # Since Python prevents instantiation of abstract classes,
        # we'll test this by directly calling the methods from the abstract class
        
        with pytest.raises(NotImplementedError, match="Subclasses must implement exists method"):
            FileSystemPort.exists(None, "test.txt")
            
        with pytest.raises(NotImplementedError, match="Subclasses must implement to_path method"):
            FileSystemPort.to_path(None, "test.txt")

    def test_incomplete_implementation_cannot_be_instantiated(self):
        """Test that incomplete implementation cannot be instantiated."""
        # Arrange
        class IncompleteFileSystem(FileSystemPort):
            def exists(self, path: Union[str, Path]) -> bool:
                return True
            # Missing to_path method

        # Act & Assert
        with pytest.raises(TypeError):
            IncompleteFileSystem()

    def test_parameter_type_annotations(self):
        """Test that parameter type annotations are correct."""
        # Arrange & Act
        import inspect
        from typing import get_type_hints
        
        # Assert parameter types
        exists_hints = get_type_hints(FileSystemPort.exists)
        assert exists_hints['path'] == Union[str, Path]
        assert exists_hints['return'] == bool
        
        to_path_hints = get_type_hints(FileSystemPort.to_path)
        assert to_path_hints['path'] == Union[str, Path]
        assert to_path_hints['return'] == Path