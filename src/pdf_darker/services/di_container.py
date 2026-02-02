"""Dependency injection container using Protocol pattern."""

from ..core.ports import PDFColorCorrector
from ..services import PDFColorService, ContentStreamService
from ..infrastructure import PikePDFAdapter, FileSystemAdapter
from ..presentation import CLIPresenter


class DIContainer:
    """Dependency injection container implementing Inversion of Control.
    
    Demonstrates Protocol-based dependency injection:
    - Dependencies typed as protocols, not implementations
    - Structural typing ensures compatibility
    - No explicit inheritance required from implementations
    """

    def __init__(self):
        """Initialize container and wire all dependencies."""
        # Infrastructure layer (adapters)
        # Note: These implement protocols via structural typing
        self._filesystem = FileSystemAdapter()
        self._content_processor = ContentStreamService()
        self._pdf_processor = PikePDFAdapter(self._content_processor)
        
        # Service layer (business logic)
        self._pdf_service = PDFColorService(self._pdf_processor, self._filesystem)
        
        # Presentation layer (UI)
        self._cli_presenter = CLIPresenter(self._pdf_service)

    def get_cli_presenter(self) -> CLIPresenter:
        """Get CLI presenter with all dependencies wired.
        
        Returns:
            Fully configured CLI presenter
        """
        return self._cli_presenter

    def get_pdf_service(self) -> PDFColorCorrector:
        """Get PDF service typed as protocol interface.
        
        Returns:
            Fully configured PDF color corrector protocol
        """
        return self._pdf_service