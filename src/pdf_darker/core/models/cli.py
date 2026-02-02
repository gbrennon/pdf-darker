"""Command line interface enums and types."""

from enum import IntEnum


class ExitStatus(IntEnum):
    """Standard exit codes for command line interface."""
    SUCCESS = 0
    ERROR = 1


class ArgumentPosition(IntEnum):
    """Position indices for command line arguments."""
    INPUT_FILE = 0
    OUTPUT_FILE = 1
    THRESHOLD = 2
    TARGET = 3


class ArgumentRequirement(IntEnum):
    """Minimum required arguments."""
    MINIMUM_ARGS = 1