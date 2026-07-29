from os import cpu_count
from string import digits

from info._processors.brands_data import PROCESSOR_BRANDS
from info._processors.common import (
    remove_extra_spaces,
    replace_all,
    substring_after,
    substring_before,
)
from info._processors.cpuids import (
    maximum_frequency_mhz as maximum_frequency_mhz_cpuid,
)
from info._processors.maximum_speeds_data import PROCESSOR_MAXIMUM_SPEEDS
from info._processors.windows_api import (
    LOGICAL_PROCESSOR_RELATIONSHIP,
    get_logical_processor_information_ex,
)


def manufacturer(raw_manufacturer: None | str) -> None | str:
    if not isinstance(raw_manufacturer, str):
        return None

    raw_manufacturer = raw_manufacturer.strip()

    if raw_manufacturer == "GenuineIntel":
        return "Intel"

    if raw_manufacturer == "AuthenticAMD":
        return "AMD"

    if raw_manufacturer:
        return raw_manufacturer

    return None


def name_intel(raw_name: str) -> str:
    raw_name = replace_all(raw_name, ["Dual-Core", " 0 "], " ")

    raw_name = substring_after(raw_name, "Gen")
    raw_name = substring_before(raw_name, "@")

    if ("GHz" in raw_name) or ("MHz" in raw_name):
        raw_name = replace_all(raw_name, ["GHz", "MHz"], " ")
        raw_name = " ".join(raw_name.split()[:-1])

    raw_name = raw_name.replace("E7- ", "E7-")

    raw_name = remove_extra_spaces(raw_name)
    xeon_e3 = raw_name.find("Xeon E3")
    if (
        (xeon_e3 != -1)
        and ("Xeon E3-" not in raw_name)
        and (xeon_e3 + 10 < len(raw_name))
        and (raw_name[xeon_e3 + 10] in digits)
    ):
        raw_name = raw_name.replace("Xeon E3", "Xeon E3-")

    return remove_extra_spaces(raw_name)


def name_amd(raw_name: str) -> str:
    raw_name = replace_all(raw_name, ["Desktop Kit", " + "], " ")

    raw_name = f" {raw_name} "

    raw_name = replace_all(
        raw_name,
        [
            " R1 ",
            " R1E ",
            " R2 ",
            " R2E ",
            " R3 ",
            " R3E ",
            " R4 ",
            " R4E ",
            " R5 ",
            " R5E ",
            " R6 ",
            " R6E ",
            " R7 ",
            " R7E ",
            " R8 ",
            " R8E ",
            " R9 ",
            " R9E ",
        ],
        " ",
    )

    raw_name = replace_all(
        raw_name,
        [
            " R1, ",
            " R1E, ",
            " R2, ",
            " R2E, ",
            " R3, ",
            " R3E, ",
            " R4, ",
            " R4E, ",
            " R5, ",
            " R5E, ",
            " R6, ",
            " R6E, ",
            " R7, ",
            " R7E, ",
            " R8, ",
            " R8E, ",
            " R9, ",
            " R9E, ",
        ],
        ", ",
    )

    raw_name = substring_before(raw_name, ",")
    raw_name = substring_before(raw_name, "with")
    raw_name = substring_before(raw_name, "w/")
    raw_name = substring_before(raw_name, "RADEON")
    raw_name = substring_before(raw_name, "Radeon")

    for word in raw_name.split():
        if "Core" in word:
            raw_name = raw_name.replace(word, " ")
    raw_name = replace_all(raw_name, ["Dual", "Triple", "Quad"], " ")

    raw_name = raw_name.replace("TurionX2", "Turion X2")
    raw_name = raw_name.replace("Microsoft Surface Edition", " ")

    return remove_extra_spaces(raw_name)


def name(raw_name: None | str, manufacturer_: None | str) -> None | str:
    if not isinstance(raw_name, str):
        return None

    raw_name = replace_all(
        raw_name, ["(R)", "(r)", "®", "(TM)", "(tm)", "™"], ""
    )
    raw_name = replace_all(
        raw_name, ["CPU", "cpu", "SOC", "SoC", "soc", "APU", "apu"], " "
    )
    raw_name = replace_all(
        raw_name,
        [
            "Processor",
            "processor",
            "Mobile",
            "mobile",
            "Technology",
            "technology",
        ],
        " ",
    )

    if manufacturer_ is not None:
        raw_name = raw_name.replace(manufacturer_, " ")

    if manufacturer_ == "Intel":
        raw_name = name_intel(raw_name)
    elif manufacturer_ == "AMD":
        raw_name = name_amd(raw_name)

    raw_name = remove_extra_spaces(raw_name)

    if raw_name:
        return raw_name

    return None


def full_name(name_: None | str, manufacturer_: None | str) -> None | str:
    if name_ is None:
        return None

    if manufacturer_ is None:
        return name_

    return f"{manufacturer_} {name_}"


def full_brand(manufacturer_: None | str, name_: None | str) -> None | str:
    if (manufacturer_ is None) or (name_ is None):
        return None

    if manufacturer_ == "AMD":
        name_ = name_.replace("PRO A12-", "A12 PRO-")
        name_ = name_.replace("PRO A10-", "A10 PRO-")
        name_ = name_.replace("PRO A8-", "A8 PRO-")
        name_ = name_.replace("PRO A6-", "A6 PRO-")
        name_ = name_.replace("PRO A4-", "A4 PRO-")

    name_ = name_.replace("-", " ")

    if manufacturer_ not in PROCESSOR_BRANDS:
        return None

    for full_brand_ in PROCESSOR_BRANDS[manufacturer_]["full"]:
        if f" {full_brand_} " in f" {name_} ":
            return full_brand_

    return "Processor"


def brand(manufacturer_: None | str, full_brand_: None | str) -> None | str:
    if (manufacturer_ is None) or (full_brand_ is None):
        return None

    if manufacturer_ not in PROCESSOR_BRANDS:
        return None

    for brand_ in PROCESSOR_BRANDS[manufacturer_]["short"]:
        if brand_ in full_brand_:
            return brand_

    return None


def number_of_cores(logical_processor_information) -> dict[str, int | str]:
    number_of_cores_ = 0

    for data in logical_processor_information["result"]:
        if (
            data.relationship
            == LOGICAL_PROCESSOR_RELATIONSHIP["relation_processor_core"]
        ):
            print((data.system_logical_processor_information_ex_union.processor.efficiency_class))
            number_of_cores_ = number_of_cores_ + 1

    if number_of_cores_:
        return {"value": number_of_cores_}

    return {"error": "0 cores"}


def number_of_threads() -> dict[str, int | str]:
    number_of_threads_ = cpu_count()
    if number_of_threads_:
        return {"value": number_of_threads_}

    return {"error": f"os.cpu_count() returned {number_of_threads_}"}


def base_frequency_mhz(
    raw_frequency_ghz_data: None | dict[str, None | int],
) -> None | int:
    if not isinstance(raw_frequency_ghz_data, dict):
        return None
    raw_base_frequency_ghz = raw_frequency_ghz_data.get("base")
    if not (isinstance(raw_base_frequency_ghz, int | float)):
        return None
    raw_base_frequency_mhz = int(raw_base_frequency_ghz)
    if raw_base_frequency_mhz:
        return raw_base_frequency_mhz
    return None


def maximum_frequency_mhz(
    manufacturer_: None | str, name_: None | str
) -> None | int:
    maximum_frequency_mhz_cpuid_ = maximum_frequency_mhz_cpuid()
    if maximum_frequency_mhz_cpuid_:
        return maximum_frequency_mhz_cpuid_

    if (manufacturer_ is None) or (name_ is None):
        return None

    if manufacturer_ not in PROCESSOR_MAXIMUM_SPEEDS:
        return None

    if name_ in PROCESSOR_MAXIMUM_SPEEDS[manufacturer_]:
        return PROCESSOR_MAXIMUM_SPEEDS[manufacturer_][name_]

    return None


def get_processor(logical_processor_information):
    result = {
        "number_of_cores": number_of_cores(logical_processor_information),
        "number_of_threads": number_of_threads(),
        "architecture": {"value": "x64"},
    }

    return result


"""
    return {
        "manufacturer": manufacturer_,
        "full_name": full_name(name_, manufacturer_),
        "name": name_,
        "full_brand": full_brand_,
        "brand": brand(manufacturer_, full_brand_),
        "number_of_cores": number_of_cores(),
        "number_of_threads": number_of_threads(),
        "base_frequency_mhz": base_frequency_mhz_,
        "maximum_frequency_mhz": maximum_frequency_mhz(manufacturer_, name_),
        "architecture": None,
    }
"""


def get_processor_info_windows_x64():
    logical_processor_information = get_logical_processor_information_ex(
        LOGICAL_PROCESSOR_RELATIONSHIP["relation_all"]
    )

    if "error" in logical_processor_information:
        return logical_processor_information

    number_of_processors = 0

    for data in logical_processor_information["result"]:
        if (
            data.relationship
            == LOGICAL_PROCESSOR_RELATIONSHIP["relation_processor_package"]
        ):
            number_of_processors = number_of_processors + 1

    if number_of_processors == 1:
        return {"processors": [get_processor(logical_processor_information)]}

    return {"error": f"{number_of_processors} processors"}


print(get_processor_info_windows_x64())
