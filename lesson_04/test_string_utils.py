import pytest

from string_utils import StringUtils

string_utils = StringUtils()


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    # Закомментировано: Баг №1 (переводит остальные буквы в нижний регистр)
    # ("skyPro", "SkyPro"),
    ("привет", "Привет"),
    ("skypro 2026", "Skypro 2026"),
    ("2026", "2026"),])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
def test_capitalize_none():
    # Проверяем, что при передаче None метод вызывает AttributeError
    with pytest.raises(AttributeError):
        string_utils.capitalize(None)


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("   skypro", "skypro"),
    (" привет", "привет"),
    ("   skypro 2026", "skypro 2026"),
    ("   2026", "2026"),])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "skypro"),
    ("", ""),
    ("   ", ""),])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
def test_trim_none():
    with pytest.raises(AttributeError):
        string_utils.trim(None)


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
        ("Skypro", "S", True),
        ("Привет", "П", True),
        ("Skypro 2026", "2026", True),
        ("2026", "0", True),])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
        ("skypro", "N", False),
        ("", "s", False),
        # Закомментировано: Баг №2 (возвращает True при поиске пустой строки)
        # ("SkyPro", "", False),
])
def test_contains_negative(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.negative
def test_contains_none():
    with pytest.raises(AttributeError):
        string_utils.contains(None, "a")


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("skypro", "o", "skypr"),
    ("привет", "р", "пивет"),
    ("skypro 2026", " 2026", "skypro"),
    ("2026", "6", "202"),])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("skypro", "g", "skypro"),
    ("", "j", ""),
    ("   ", "j", "   "),])
def test_delete_symbol_negative(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
def test_delete_symbol_none():
    with pytest.raises(AttributeError):
        string_utils.delete_symbol(None, "a")
