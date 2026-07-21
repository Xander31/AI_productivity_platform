from ai_assistant.api import normalize_name
from ai_assistant.config import Settings


def test_settings_load_env():
    settings = Settings()

    assert settings.api_key == "msfhjk$aslifja$$$$"


def test_debug_enabled():
    settings = Settings()

    assert settings.debug is False


def test_name1():
    assert normalize_name("  xander    ") == "Xander"


def test_name2():
    assert normalize_name("HOKJ") == "Hokj"


def test_name3():
    assert normalize_name("  alize    ") == "Alize"
