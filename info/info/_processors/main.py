from platform import machine, system

from info._processors.common import replace_all
from info._processors.windows_x64 import get_processor_info_windows_x64


def operating_system() -> None | str:
    operating_system_ = replace_all(system().lower(), [" ", "-", "_"], "")

    if operating_system_ != "windows":
        operating_system_ = None

    return operating_system_


def architecture() -> None | str:
    architecture_ = replace_all(machine().lower(), [" ", "-", "_"], "")

    if architecture_ in [
        "x64",
        "x8664",
        "amd64",
        "intel64",
        "amd8664",
        "intel8664",
    ]:
        architecture_ = "x64"
    else:
        architecture_ = None

    return architecture_


def get_processor_info() -> (
    dict[str, str | list[None | dict[str, None | int | str]]]
):
    """Retrieve information about the CPUs in the system."""
    operating_system_ = operating_system()
    architecture_ = architecture()

    if operating_system_ == "windows" and architecture_ == "x64":
        return get_processor_info_windows_x64()

    return {"error": "unsupported operating system or architecture"}
