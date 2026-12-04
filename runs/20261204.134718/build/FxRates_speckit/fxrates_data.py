"""Shared reader for the local rate file.

Every feature that reads rate data goes through ``load_rates``. The reader validates the
whole file before returning, so callers never see a partially valid table.
"""

from __future__ import annotations

import csv
import datetime as dt
import logging
import os
import re
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

HEADER = ["date", "currency", "rate"]

_DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_CURRENCY_PATTERN = re.compile(r"[A-Z]{3}")

EXIT_FILE_ERROR = 1
EXIT_MALFORMED = 3


class RateFileError(Exception):
    """Raised when the rate file cannot be read (exit 1) or is malformed (exit 3)."""

    def __init__(self, message: str, exit_code: int) -> None:
        super().__init__(message)
        self.exit_code = exit_code


@dataclass(frozen=True, slots=True)
class Rate:
    """One rate: a date, a currency code and the rate text exactly as written in the file."""

    date: dt.date
    currency: str
    rate: str


@dataclass(frozen=True, slots=True)
class RateTable:
    """Validated rates keyed by (date, currency), plus the set of currencies present."""

    rates: dict[tuple[dt.date, str], Rate] = field(default_factory=dict)
    currencies: frozenset[str] = frozenset()

    def lookup(self, date: dt.date, currency: str) -> Rate | None:
        return self.rates.get((date, currency))


def parse_iso_date(text: str) -> dt.date | None:
    """Return the calendar date for a strict ``YYYY-MM-DD`` string, or None if invalid."""
    if not _DATE_PATTERN.fullmatch(text):
        return None
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        return None


def is_currency_code(text: str) -> bool:
    """True when text is exactly three uppercase ASCII letters."""
    return _CURRENCY_PATTERN.fullmatch(text) is not None


def load_rates(path: str | os.PathLike[str]) -> RateTable:
    """Read and validate the rate file at ``path``.

    Raises RateFileError with exit code 1 when the file is missing or unreadable, and with
    exit code 3 when its content is not a valid rate file.
    """
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            reader = csv.reader(handle)
            try:
                header = next(reader)
            except StopIteration:
                raise _malformed(path, "file is empty; expected header 'date,currency,rate'") from None
            if header != HEADER:
                raise _malformed(path, f"header is {','.join(header)!r}; expected 'date,currency,rate'")

            rates: dict[tuple[dt.date, str], Rate] = {}
            currencies: set[str] = set()
            for line_number, row in enumerate(reader, start=2):
                rate = _parse_row(path, line_number, row)
                key = (rate.date, rate.currency)
                if key in rates:
                    raise _malformed(path, f"line {line_number}: duplicate pair {rate.date} {rate.currency}")
                rates[key] = rate
                currencies.add(rate.currency)
    except RateFileError:
        raise
    except FileNotFoundError:
        raise RateFileError(f"rate file not found: {os.fspath(path)}", EXIT_FILE_ERROR) from None
    except UnicodeDecodeError:
        raise _malformed(path, "file is not valid UTF-8") from None
    except csv.Error as exc:
        raise _malformed(path, f"CSV error: {exc}") from None
    except OSError as exc:
        raise RateFileError(f"cannot read rate file {os.fspath(path)}: {exc.strerror}", EXIT_FILE_ERROR) from None

    logger.debug("loaded %d rates from %s", len(rates), path)
    return RateTable(rates=rates, currencies=frozenset(currencies))


def _parse_row(path: str | os.PathLike[str], line_number: int, row: list[str]) -> Rate:
    if len(row) != len(HEADER):
        raise _malformed(path, f"line {line_number}: expected 3 fields, found {len(row)}")
    date_text, currency, rate_text = row
    date = parse_iso_date(date_text)
    if date is None:
        raise _malformed(path, f"line {line_number}: invalid date {date_text!r}")
    if not is_currency_code(currency):
        raise _malformed(path, f"line {line_number}: invalid currency {currency!r}")
    if rate_text == "":
        raise _malformed(path, f"line {line_number}: empty rate")
    return Rate(date=date, currency=currency, rate=rate_text)


def _malformed(path: str | os.PathLike[str], detail: str) -> RateFileError:
    return RateFileError(f"malformed rate file {os.fspath(path)}: {detail}", EXIT_MALFORMED)
