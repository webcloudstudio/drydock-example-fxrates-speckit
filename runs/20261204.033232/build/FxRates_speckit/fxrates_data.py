"""Shared rate-file reader and validation.

Every feature that reads rate data goes through ``load_rates``. The reader owns the
file contract from FR-002: the exact header ``date,currency,rate``, ISO calendar dates,
three-letter currency codes, a positive decimal rate kept as text, and at most one row
per date and currency pair.
"""

from __future__ import annotations

import csv
import datetime
import io
import os
import re
from dataclasses import dataclass
from decimal import Decimal

HEADER: tuple[str, str, str] = ("date", "currency", "rate")

_DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_CURRENCY_PATTERN = re.compile(r"[A-Z]{3}")
_RATE_PATTERN = re.compile(r"[0-9]+(?:\.[0-9]+)?")


class RateFileError(Exception):
    """Base class for rate-file failures; ``exit_code`` is the CLI status to report."""

    exit_code: int = 1


class RateFileUnreadable(RateFileError):
    """The FILE is missing or cannot be read (exit 1)."""

    exit_code = 1


class MalformedRateFile(RateFileError):
    """The FILE does not follow the rate-file contract (exit 3)."""

    exit_code = 3


@dataclass(frozen=True)
class Rate:
    """One rate row. ``rate`` is the field text exactly as written in the file."""

    date: datetime.date
    currency: str
    rate: str


def parse_iso_date(text: str) -> datetime.date | None:
    """Return the calendar date for a strict ``YYYY-MM-DD`` string, or None if invalid."""
    if not _DATE_PATTERN.fullmatch(text):
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        return None


def is_valid_currency(text: str) -> bool:
    """True when ``text`` is exactly three uppercase ASCII letters."""
    return _CURRENCY_PATTERN.fullmatch(text) is not None


def _is_valid_rate(text: str) -> bool:
    if not _RATE_PATTERN.fullmatch(text):
        return False
    return Decimal(text) > 0


def load_rates(path: str | os.PathLike[str]) -> tuple[Rate, ...]:
    """Read and validate a rate file, returning its rows in file order.

    Raises ``RateFileUnreadable`` when the file cannot be read and ``MalformedRateFile``
    when its contents break the contract.
    """
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError as exc:
        raise MalformedRateFile(f"{path} is not UTF-8 text: {exc.reason}") from exc
    except OSError as exc:
        raise RateFileUnreadable(f"cannot read rate file {path}: {exc.strerror}") from exc

    try:
        return _parse_rows(text, str(path))
    except csv.Error as exc:
        raise MalformedRateFile(f"{path} is not valid CSV: {exc}") from exc


def _parse_rows(text: str, path: str) -> tuple[Rate, ...]:
    reader = csv.reader(io.StringIO(text, newline=""))
    try:
        header = next(reader)
    except StopIteration:
        raise MalformedRateFile(f"{path} is empty; expected header {','.join(HEADER)}") from None
    if tuple(header) != HEADER:
        raise MalformedRateFile(
            f"{path} header is {','.join(header)!r}; expected {','.join(HEADER)!r}"
        )

    rates: list[Rate] = []
    seen: set[tuple[datetime.date, str]] = set()
    for line_number, row in enumerate(reader, start=2):
        rate = _parse_row(row, path, line_number)
        key = (rate.date, rate.currency)
        if key in seen:
            raise MalformedRateFile(
                f"{path} line {line_number}: duplicate row for {rate.date.isoformat()} {rate.currency}"
            )
        seen.add(key)
        rates.append(rate)
    return tuple(rates)


def _parse_row(row: list[str], path: str, line_number: int) -> Rate:
    if len(row) != len(HEADER):
        raise MalformedRateFile(
            f"{path} line {line_number}: expected {len(HEADER)} fields, found {len(row)}"
        )
    date_text, currency, rate_text = row
    parsed_date = parse_iso_date(date_text)
    if parsed_date is None:
        raise MalformedRateFile(f"{path} line {line_number}: invalid date {date_text!r}")
    if not is_valid_currency(currency):
        raise MalformedRateFile(f"{path} line {line_number}: invalid currency {currency!r}")
    if not _is_valid_rate(rate_text):
        raise MalformedRateFile(f"{path} line {line_number}: invalid rate {rate_text!r}")
    return Rate(date=parsed_date, currency=currency, rate=rate_text)
