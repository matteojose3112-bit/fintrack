"""Exact decimal validation for the legacy personal-finance API.

The API accepts decimal strings, validates the ISO 4217 minor-unit exponent,
and never converts monetary values to binary floating point.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import re

from .currency import DEFAULT_CURRENCY_REGISTRY

_CURRENCY_CODE = re.compile(r"^[A-Z]{3}$")
_AMOUNT = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$")


@dataclass(frozen=True, slots=True)
class LegacyMoney:
    amount: Decimal
    currency: str
    exponent: int

    @classmethod
    def parse(cls, amount: str, currency: str, *, positive: bool = True) -> "LegacyMoney":
        if not isinstance(amount, str):
            raise TypeError("amount must be a decimal string; floats are not accepted")
        if not isinstance(currency, str) or not _CURRENCY_CODE.fullmatch(currency):
            raise ValueError("currency must be a three-letter ISO 4217 code")
        currency = currency.upper()
        definition = DEFAULT_CURRENCY_REGISTRY.get_money_unit(currency)
        exponent = definition.minor_unit_exponent
        assert exponent is not None
        if not _AMOUNT.fullmatch(amount):
            raise ValueError("amount must be a plain non-negative decimal string")
        try:
            value = Decimal(amount)
        except InvalidOperation as exc:
            raise ValueError("amount must be a valid decimal") from exc
        if not value.is_finite():
            raise ValueError("amount must be finite")
        if positive and value <= 0:
            raise ValueError("amount must be greater than zero")
        if not positive and value < 0:
            raise ValueError("amount cannot be negative")
        fractional_digits = max(0, -value.as_tuple().exponent)
        if fractional_digits > exponent:
            raise ValueError(
                f"{currency} supports at most {exponent} fractional digit(s)"
            )
        quantum = Decimal(1).scaleb(-exponent)
        normalized = value.quantize(quantum)
        return cls(normalized, currency, exponent)

    @property
    def minor_units(self) -> int:
        return int(self.amount.scaleb(self.exponent))

    def to_string(self) -> str:
        return f"{self.amount:.{self.exponent}f}"
