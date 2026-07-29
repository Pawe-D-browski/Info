from ctypes import (
    CDLL,
    CFUNCTYPE,
    POINTER,
    Structure,
    addressof,
    c_int,
    c_long,
    c_size_t,
    c_ubyte,
    c_uint32,
    c_ulong,
    c_void_p,
    memmove,
)
from platform import system

_POSIX_64_OPERATION_CODES = [
    83,
    137,
    240,
    137,
    209,
    15,
    162,
    137,
    7,
    137,
    95,
    4,
    137,
    79,
    8,
    137,
    87,
    12,
    91,
    195,
]

_WINDOWS_64_OPERATION_CODES = [
    83,
    137,
    208,
    73,
    137,
    201,
    68,
    137,
    193,
    15,
    162,
    65,
    137,
    1,
    65,
    137,
    89,
    4,
    65,
    137,
    73,
    8,
    65,
    137,
    81,
    12,
    91,
    195,
]


class CPUIDStruct(Structure):
    _fields_ = (
        ("eax", c_uint32),
        ("ebx", c_uint32),
        ("ecx", c_uint32),
        ("edx", c_uint32),
    )


def is_windows() -> bool:
    return system() == "Windows"


if not is_windows():
    import mmap

    if hasattr(mmap, "MAP_ANONYMOUS"):
        map_anonymous = mmap.MAP_ANONYMOUS
    if hasattr(mmap, "MAP_PRIVATE"):
        map_private = mmap.MAP_PRIVATE
    if hasattr(mmap, "PROT_EXEC"):
        prot_exec = mmap.PROT_EXEC
    if hasattr(mmap, "PROT_READ"):
        prot_read = mmap.PROT_READ
    if hasattr(mmap, "PROT_WRITE"):
        prot_write = mmap.PROT_WRITE
    from mmap import mmap as memory_map


def cpuid_windows(eax: int) -> None | dict[str, int]:
    kernel = CDLL("kernel32.dll")
    opc = _WINDOWS_64_OPERATION_CODES
    size = len(opc)
    code = (c_ubyte.__mul__(size))(*opc)

    kernel.VirtualAlloc.restype = c_void_p
    kernel.VirtualAlloc.argtypes = [
        c_void_p,
        c_size_t,
        c_ulong,
        c_ulong,
    ]
    address = kernel.VirtualAlloc(None, size, 4096, 64)
    if not address:
        exception_message = "Info CPUID could not allocate RWX memory"
        raise MemoryError(exception_message) from None

    memmove(address, code, size)
    function_type = CFUNCTYPE(None, POINTER(CPUIDStruct), c_uint32, c_uint32)
    function_pointer = function_type(address)

    struct = CPUIDStruct()
    function_pointer(struct, eax, 0)
    result = {
        "eax": struct.eax,
        "ebx": struct.ebx,
        "ecx": struct.ecx,
        "edx": struct.edx,
    }

    kernel.VirtualFree.restype = c_long
    kernel.VirtualFree.argtypes = [
        c_void_p,
        c_size_t,
        c_ulong,
    ]
    kernel.VirtualFree(address, 0, 32768)

    return result


def cpuid_non_windows(eax: int) -> None | dict[str, int]:
    opc = _POSIX_64_OPERATION_CODES
    size = len(opc)
    code = (c_ubyte.__mul__(size))(*opc)

    args = {
        "fileno": -1,
        "length": size,
        "flags": map_private | map_anonymous,
        "prot": prot_write | prot_read | prot_exec,
    }

    memory = memory_map(**args)
    memory.write(code)
    address = addressof(c_int.from_buffer(memory))

    func_type = CFUNCTYPE(None, POINTER(CPUIDStruct), c_uint32, c_uint32)
    function_pointer = func_type(address)

    struct = CPUIDStruct()
    function_pointer(struct, eax, 0)
    result = {
        "eax": struct.eax,
        "ebx": struct.ebx,
        "ecx": struct.ecx,
        "edx": struct.edx,
    }
    memory.close()

    return result


def run_cpuid(eax: int) -> None | dict[str, int]:
    if is_windows():
        return cpuid_windows(eax)

    return cpuid_non_windows(eax)


def maximum_frequency_mhz() -> None | int:
    cpuid_maximum_frequency_leaf = 22
    cpuid_maximum_leaf = run_cpuid(0)
    if (
        cpuid_maximum_leaf is not None
        and cpuid_maximum_leaf["eax"] < cpuid_maximum_frequency_leaf
    ):
        return None

    result = run_cpuid(cpuid_maximum_frequency_leaf)

    if result is not None and result["ebx"]:
        return result["ebx"]

    return None
