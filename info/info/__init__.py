"""The python package for retrieving hardware and system information."""

from info import _processors

get_processor_info = _processors.get_processor_info

__all__ = [
    "get_processor_info",
]
