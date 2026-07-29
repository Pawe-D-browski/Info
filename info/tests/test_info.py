import pytest

from info import get_processor_info


def test_get_processor_info() -> None:
    results = get_processor_info()
    print(results)
    assert results
    assert "error" not in results
    assert "processors" in results


if __name__ == "__main__":
    pytest.main(["-v", "-s", "-p no:cacheprovider", "--color=yes"])
