def remove_extra_spaces(string_: str) -> str:
    return " ".join(string_.split())


def replace_all(input_: str, strings: list[str], with_string: str) -> str:
    for string_ in strings:
        input_ = input_.replace(string_, with_string)
    return input_


def substring_before(string_: str, before: str) -> str:
    return string_.split(before, 1)[0]


def substring_after(string_: str, after: str) -> str:
    return string_.split(after, 1)[-1]
