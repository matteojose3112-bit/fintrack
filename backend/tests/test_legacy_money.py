import pytest
from decimal import Decimal

from app.domain.legacy_money import LegacyMoney


@pytest.mark.parametrize(
    ("amount", "currency", "canonical", "minor"),
    [
        ("12.34", "USD", "12.34", 1234),
        ("12.3", "COP", "12", 12),  # COP has zero minor-unit exponent in this registry snapshot.
        ("120", "JPY", "120", 120),
        ("1.234", "KWD", "1.234", 1234),
    ],
)
def test_legacy_money_uses_registry_precision(amount, currency, canonical, minor):
    money = LegacyMoney.parse(amount, currency)
    assert money.to_string() == canonical
    assert money.minor_units == minor


def test_legacy_money_rejects_binary_float():
    with pytest.raises(TypeError, match="decimal string"):
        LegacyMoney.parse(0.1, "USD")


def test_legacy_money_rejects_precision_beyond_currency_exponent():
    with pytest.raises(ValueError, match="fractional digit"):
        LegacyMoney.parse("1.001", "USD")


def test_legacy_money_rejects_unknown_and_historical_currency():
    with pytest.raises(ValueError):
        LegacyMoney.parse("1.00", "ZZZ")


@pytest.mark.parametrize("amount", ["-1", "1e3", "NaN", "Infinity", ".5", "01.20"])
def test_legacy_money_rejects_ambiguous_decimal_syntax(amount):
    with pytest.raises(ValueError):
        LegacyMoney.parse(amount, "USD")


def test_legacy_money_requires_positive_amount_by_default():
    with pytest.raises(ValueError, match="greater than zero"):
        LegacyMoney.parse("0", "USD")
