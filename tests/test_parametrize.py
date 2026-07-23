import pytest

from ai_assistant.api import normalize_name


# Parametrize:
@pytest.mark.parametrize(
    "input_name, expected",
    [("  xander    ", "Xander"), ("HOKJ", "Hokj"), ("  alize    ", "Alize")],
)
def test_normalize_name(input_name, expected):
    assert normalize_name(input_name) == expected

