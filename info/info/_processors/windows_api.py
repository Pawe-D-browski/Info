from ctypes import (
    POINTER,
    Structure,
    Union,
    c_uint32,
    c_ulonglong,
    windll,
    wintypes,
)
from ctypes.wintypes import BYTE, DWORD, WORD

LOGICAL_PROCESSOR_RELATIONSHIP = {
    "relation_processor_core": 0,
    "relation_numa_node": 1,
    "relation_cache": 2,
    "relation_processor_package": 3,
    "relation_group": 4,
    "relation_processor_die": 5,
    "relation_numa_node_ex": 6,
    "relation_processor_module": 7,
    "relation_all": 65535,
}

PROCESSOR_CACHE_TYPE = {
    "cache_unified": 0,
    "cache_instruction": 1,
    "cache_data": 2,
    "cache_trace": 3,
    "cache_unknown": 4,
}

ANYSIZE_ARRAY = 1
ERROR_INSUFFICIENT_BUFFER = 122


class GroupAffinity(Structure):
    _fields_ = (
        ("mask", c_ulonglong),
        ("group", WORD),
        ("reserved", WORD.__mul__(3)),
    )


class ProcessorRelationship(Structure):
    _fields_ = (
        ("flags", BYTE),
        ("efficiency_class", BYTE),
        ("reserved", BYTE.__mul__(20)),
        ("group_count", WORD),
        ("group_mask", GroupAffinity.__mul__(ANYSIZE_ARRAY)),
    )


class NumaNodeRelationshipUnion(Union):
    _fields_ = (
        ("group_mask", GroupAffinity),
        ("group_masks", GroupAffinity.__mul__(ANYSIZE_ARRAY)),
    )


class NumaNodeRelationship(Structure):
    _fields_ = (
        ("node_number", DWORD),
        ("reserved", BYTE.__mul__(18)),
        ("group_count", WORD),
        ("numa_node_relationship_union", NumaNodeRelationshipUnion),
    )


class CacheRelationshipUnion(Union):
    _fields_ = (
        ("group_mask", GroupAffinity),
        ("group_masks", GroupAffinity.__mul__(ANYSIZE_ARRAY)),
    )


class CacheRelationship(Structure):
    _fields_ = (
        ("level", BYTE),
        ("associativity", BYTE),
        ("line_size", WORD),
        ("cache_size", DWORD),
        ("type", c_uint32),
        ("reserved", BYTE.__mul__(18)),
        ("group_count", WORD),
        ("cache_relationship_union", CacheRelationshipUnion),
    )


class ProcessorGroupInfo(Structure):
    _fields_ = (
        ("maximum_processor_count", BYTE),
        ("active_processor_count", BYTE),
        ("reserved", BYTE.__mul__(38)),
        ("active_processor_mask", c_ulonglong),
    )


class GroupRelationship(Structure):
    _fields_ = (
        ("maximum_group_count", WORD),
        ("active_group_count", WORD),
        ("reserved", BYTE.__mul__(20)),
        ("group_info", ProcessorGroupInfo.__mul__(ANYSIZE_ARRAY)),
    )


class SystemLogicalProcessorInformationExUnion(Union):
    _fields_ = (
        ("processor", ProcessorRelationship),
        ("numa_node", NumaNodeRelationship),
        ("cache", CacheRelationship),
        ("group", GroupRelationship),
    )


class SystemLogicalProcessorInformationEx(Structure):
    _fields_ = (
        ("relationship", c_uint32),
        ("size", DWORD),
        (
            "system_logical_processor_information_ex_union",
            SystemLogicalProcessorInformationExUnion,
        ),
    )


try:
    GetLastError = windll.kernel32.GetLastError
    GetLastError.restype = DWORD

    GetLogicalProcessorInformationEx = (
        windll.kernel32.GetLogicalProcessorInformationEx
    )
    GetLogicalProcessorInformationEx.argtypes = (
        c_uint32,
        POINTER(BYTE),
        POINTER(DWORD),
    )
    GetLogicalProcessorInformationEx.restype = wintypes.BOOL

    api_available = True
except AttributeError:
    api_available = False


def pad_bytes(bytes_, length):
    difference = length - len(bytes_)
    if difference > 0:
        bytes_ = bytes_ + (b"\x00" * difference)
    return bytes_


def decode_logical_processor_information_buffer(buffer):
    buffer = bytes(buffer)
    offset = 0
    results = []
    while offset < len(buffer):
        result = buffer[offset:]
        result = pad_bytes(result, 80)
        result = SystemLogicalProcessorInformationEx.from_buffer_copy(result)

        if result.size == 0:
            break

        offset = offset + result.size

        results.append(result)

    return {"result": results}


def get_logical_processor_information_ex(relationship_type):
    if not api_available:
        return {"error": "windows api unavailable"}

    relationship_type = c_uint32(relationship_type)
    returned_length = 8192
    buffer = (BYTE.__mul__(returned_length))()
    returned_length = DWORD(returned_length)

    success = bool(
        GetLogicalProcessorInformationEx(
            relationship_type, buffer, returned_length
        )
    )

    if success:
        return decode_logical_processor_information_buffer(buffer)

    last_error = GetLastError()
    if last_error != ERROR_INSUFFICIENT_BUFFER:
        return {
            "error": (
                f"GetLogicalProcessorInformationEx"
                f" returned {last_error} (first call)"
            )
        }

    if returned_length.value <= 0:
        return {
            "error": (
                f"GetLogicalProcessorInformationEx"
                f" requested {returned_length.value} size buffer"
            )
        }

    buffer = (BYTE.__mul__(returned_length.value))()

    success = bool(
        GetLogicalProcessorInformationEx(
            relationship_type,
            buffer,
            returned_length,
        )
    )

    if success:
        return decode_logical_processor_information_buffer(buffer)

    return {
        "error": (
            f"GetLogicalProcessorInformationEx"
            f" returned {GetLastError()} (second call)"
        )
    }
