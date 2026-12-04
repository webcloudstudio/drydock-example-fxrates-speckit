"""Command-line entry point: ``python fxrates.py --data FILE quote DATE CUR [CUR ...]``.

Arguments are read from argv, results go to stdout and diagnostics go to stderr.
"""

from __future__ import annotations

import argparse
import datetime as dt
import logging
import sys
from collections.abc import Sequence

from check_environment import require_environment
from fxrates_data import (
    RateFileError,
    RateTable,
    is_currency_code,
    load_rates,
    parse_iso_date,
)

logger = logging.getLogger("fxrates")

EXIT_OK = 0
EXIT_USAGE = 2
EXIT_MISSING_DATE = 4
EXIT_UNKNOWN_CURRENCY = 5


class QuoteError(Exception):
    """A quote could not be produced. Carries the exit code and a diagnostic."""

    def __init__(self, message: str, exit_code: int) -> None:
        super().__init__(message)
        self.exit_code = exit_code


def _date_argument(text: str) -> dt.date:
    parsed = parse_iso_date(text)
    if parsed is None:
        raise argparse.ArgumentTypeError(f"invalid DATE {text!r}; expected a YYYY-MM-DD calendar date")
    return parsed


def _currency_argument(text: str) -> str:
    if not is_currency_code(text):
        raise argparse.ArgumentTypeError(f"invalid CUR {text!r}; expected three uppercase ASCII letters")
    return text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fxrates.py", description="Quote euro exchange rates by date.")
    parser.add_argument("--data", required=True, metavar="FILE", help="UTF-8 CSV rate file")
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND", required=True)

    quote = subparsers.add_parser("quote", help="print the rate of one or more currencies on a date")
    quote.add_argument("date", type=_date_argument, metavar="DATE", help="YYYY-MM-DD")
    quote.add_argument(
        "currencies", type=_currency_argument, nargs="+", metavar="CUR", help="three uppercase letters"
    )
    return parser


def quote(table: RateTable, date: dt.date, currencies: Sequence[str]) -> list[str]:
    """Return one output line per currency in argument order.

    All currencies are checked before any line is produced, so a failure yields no output.
    Unknown currencies (exit 5) are reported before missing dates (exit 4).
    """
    unknown = [cur for cur in currencies if cur not in table.currencies]
    if unknown:
        raise QuoteError(f"no rows in rate file for currency {unknown[0]}", EXIT_UNKNOWN_CURRENCY)

    lines: list[str] = []
    for cur in currencies:
        rate = table.lookup(date, cur)
        if rate is None:
            raise QuoteError(f"no rate for {cur} on {date.isoformat()}", EXIT_MISSING_DATE)
        lines.append(f"{date.isoformat()} {cur} {rate.rate}")
    return lines


def run(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        table = load_rates(args.data)
        if args.command == "quote":
            lines = quote(table, args.date, args.currencies)
        else:  # pragma: no cover - argparse rejects unknown subcommands before this point
            parser.error(f"unknown command {args.command!r}")
    except (RateFileError, QuoteError) as exc:
        print(f"fxrates: {exc}", file=sys.stderr)
        return exc.exit_code

    for line in lines:
        sys.stdout.write(line + "\n")
    return EXIT_OK


def main(argv: Sequence[str] | None = None) -> int:
    if not require_environment():
        return 1
    return run(argv)


if __name__ == "__main__":
    sys.exit(main())
