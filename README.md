# PDF Darker

[![Tests](https://img.shields.io/badge/tests-80%20passed-brightgreen)](tests/)
[![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)](htmlcov/)
[![Python](https://img.shields.io/badge/python-3.14%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A CLI tool for selectively darkening light gray elements (like thumb cluster buttons) in PDF files while preserving document aesthetics. Built with clean architecture principles and comprehensive testing.

## 🎯 Features

- **Selective Processing**: Only darkens very light grays (RGB > 0.8) to preserve document design
- **Smart Color Detection**: Distinguishes between grays and actual colors using color difference thresholds
- **Scale Agnostic**: Handles both 0-1 and 0-255 RGB color scales automatically
- **Configurable**: Customizable threshold, target darkness, and color difference parameters
- **Clean Architecture**: Hexagonal architecture with dependency injection and port/adapter pattern
- **Comprehensive Testing**: 100% test coverage with 80 tests across 11 test files
- **Professional CLI**: Clean command-line interface with helpful usage messages

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/gbrennon/pdf-darker

cd pdf-darker

# Install the project and its dependencies
uv sync

# The CLI is now available as 'pdf-darker'
```

### Basic Usage

```bash
# Process a PDF with default settings (creates input_fixed.pdf)
uv run pdf-darker input.pdf

# Specify output file
uv run pdf-darker input.pdf output.pdf

# Customize threshold and target darkness
uv run pdf-darker input.pdf output.pdf 0.85 0.20

# Get help
uv run pdf-darker
```

### Advanced Usage (Programmatic API)

```python
from pdf_darker import ApplicationService, ColorProcessingConfig

# Create application instance
app = ApplicationService()

# Configure processing parameters
config = ColorProcessingConfig(
    threshold=0.85,    # Only process colors lighter than this
    target=0.20,       # Target darkness level
    max_color_diff=0.05  # Maximum difference for gray detection
)

# Process PDF
result = app.process_pdf("input.pdf", "output.pdf", config)

if result.success:
    print(f"✅ Processed {result.pages_processed} pages")
    print(f"✅ Modified {result.colors_changed} color sections")
else:
    print(f"❌ Error: {result.error_message}")
```

## 🏗️ Architecture

This project follows **Hexagonal Architecture** (Ports and Adapters) with clean separation of concerns:

```
src/pdf_darker/
├── core/                   # Domain layer
│   ├── models/            # Domain entities
│   │   ├── config.py      # ColorProcessingConfig
│   │   └── result.py      # ProcessingResult
│   └── ports/             # Interface definitions
│       ├── pdf_processor.py      # PDF processing interface
│       ├── content_processor.py  # Content stream interface
│       └── filesystem.py         # File system interface
├── services/              # Application layer
│   ├── pdf_color_service.py     # Main business logic
│   ├── content_stream_service.py # Color processing algorithms
│   └── application_service.py    # Dependency injection & coordination
├── infrastructure/        # Infrastructure layer
│   ├── pdf_adapter.py     # PikePDF implementation
│   └── filesystem_adapter.py # File system operations
├── __init__.py           # Package entry point with main()
└── __main__.py           # Module execution support
```

### Design Principles

- **Dependency Inversion**: Services depend on interfaces, not implementations
- **Single Responsibility**: Each class has one clear purpose
- **Dependency Injection**: Loose coupling through constructor injection
- **Interface Segregation**: Small, focused interfaces
- **Open/Closed**: Easy to extend with new adapters

## 🧪 Development

### Requirements

- Python 3.14+
- [uv](https://github.com/astral-sh/uv) package manager
- pikepdf library for PDF processing

### Setup

```bash
# Clone and enter directory
git clone <repository-url>
cd pdf-darker

# Install project in development mode with dev dependencies
uv sync --dev

# Run tests
uv run pytest
```

### Testing

All testing configuration is centralized in `pyproject.toml`:

```bash
# Run all tests with coverage (default configuration)
uv run pytest

# Run tests with different options
uv run pytest -v                    # Verbose output
uv run pytest --cov-report=term     # Terminal coverage only
uv run pytest --no-cov             # Skip coverage
uv run pytest -k "test_name"       # Run specific test pattern
```

The project has **100% test coverage** with comprehensive test suite:

```bash
# Run all tests with coverage
uv run pytest

# Run specific test categories
uv run pytest tests/pdf_darker/core/        # Domain model tests
uv run pytest tests/pdf_darker/services/    # Service layer tests
uv run pytest tests/pdf_darker/infrastructure/  # Infrastructure tests

# Generate HTML coverage report
uv run pytest --cov-report=html
```

**Test Statistics:**
- ✅ 80 tests across 11 test files
- ✅ 100% coverage on all 17 modules
- ✅ AAA pattern (Arrange, Act, Assert)
- ✅ Comprehensive mocking and dependency injection testing
- ✅ Edge case and error path coverage

### Test Structure

```
tests/
├── pdf_darker/
│   ├── core/
│   │   ├── models/          # Domain model tests
│   │   └── ports/           # Interface tests
│   ├── services/            # Service layer tests
│   ├── infrastructure/      # Adapter tests
│   └── test_main.py        # CLI entry point tests
```

## 📖 CLI Reference

### Command Format

```bash
uv run pdf-darker input.pdf [output.pdf] [threshold] [target]
```

### Parameters

- **input.pdf**: Source PDF file to process (required)
- **output.pdf**: Output file path (optional, defaults to `input_fixed.pdf`)
- **threshold**: Only darken colors lighter than this value (optional, default: 0.80)
- **target**: Target darkness level (optional, default: 0.25)

### Examples

```bash
# Basic usage - darkens very light grays in document.pdf
uv run pdf-darker document.pdf

# Specify output file
uv run pdf-darker document.pdf darkened_document.pdf

# Conservative processing (thumb buttons only)
uv run pdf-darker document.pdf output.pdf 0.90 0.20

# More aggressive processing
uv run pdf-darker document.pdf output.pdf 0.70 0.15

# Subtle darkening
uv run pdf-darker document.pdf output.pdf 0.80 0.35
```

## 🔧 Configuration

### Processing Parameters

- **threshold** (0.0-1.0): Only colors lighter than this are processed
  - `0.80` (default): Balanced processing
  - `0.85-0.90`: Very selective (thumb buttons only)
  - `0.70-0.75`: More aggressive

- **target** (0.0-1.0): Target darkness level
  - `0.25` (default): Moderate darkening
  - `0.15-0.20`: Darker result
  - `0.30-0.40`: Lighter result

- **max_color_diff** (0.0-1.0): Maximum RGB difference to consider as gray
  - `0.1` (default): Strict gray detection - automatically configured

## 📖 API Reference

### ColorProcessingConfig

Configuration for PDF color processing.

```python
@dataclass
class ColorProcessingConfig:
    threshold: float = 0.80      # Only darken colors lighter than this (0.0-1.0)
    target: float = 0.25         # Target darkness level (0.0-1.0)
    max_color_diff: float = 0.1  # Max difference for gray detection (0.0-1.0)
```

### ProcessingResult

Result of PDF processing operation.

```python
@dataclass
class ProcessingResult:
    pages_processed: int    # Number of pages processed
    colors_changed: int     # Number of color sections modified
    success: bool          # Whether operation succeeded
    error_message: str = ""  # Error details if failed
```

### ApplicationService

Main application service with dependency injection.

```python
class ApplicationService:
    def process_pdf(self, input_path, output_path, config) -> ProcessingResult
    def run_cli(self, args: list[str]) -> int  # CLI interface
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes following the architecture patterns
4. Ensure tests pass and coverage remains 100%
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Development Guidelines

- Follow the existing architecture patterns (ports/adapters)
- Write tests for all new code (maintain 100% coverage)
- Use dependency injection for loose coupling
- Follow AAA pattern in tests
- Keep single responsibility principle
- Update documentation for new features

## 📋 Project Structure

```
pdf-darker/
├── src/
│   └── pdf_darker/          # Main package
│       ├── core/           # Domain layer (models, ports)
│       ├── services/       # Application layer
│       ├── infrastructure/ # Infrastructure layer
│       ├── __init__.py     # Package entry point
│       └── __main__.py     # Module execution
├── tests/                  # Test suite (mirrors src structure)
├── pyproject.toml         # Project configuration
├── uv.lock                # Dependency lock file
└── README.md              # This file
```

## 🏆 Quality Metrics

- ✅ **100% Test Coverage** across all modules
- ✅ **Clean Architecture** with proper separation of concerns
- ✅ **Dependency Injection** for loose coupling
- ✅ **Type Hints** throughout codebase
- ✅ **Professional CLI** with proper entry points
- ✅ **Error Handling** with detailed error messages
- ✅ **Comprehensive Testing** with edge case coverage

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Support

For questions, issues, or contributions:
1. Check existing [Issues](../../issues)
2. Create a new issue with detailed description
3. Join discussions in [Discussions](../../discussions)

---

*A modern Python CLI tool built with ❤️ using clean architecture and 100% test coverage*
