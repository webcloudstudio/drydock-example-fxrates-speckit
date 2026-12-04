"""FxRates command-line entry point: argument parsing and subcommand dispatch.

Usage: python fxrates.py --data FILE quote DATE CUR [CUR ...]

Standard output carries results; standard error carries diagnostics. Usage errors
exit 2 (argparse), and rate-file failures come from ``fxrates_data``.
"""

from __future__ import annotations

import argparse
import datetime
import sys
from collections.abc import Sequence

from check_environment import require_environment
from fxrates_data import (
    Rate,
    RateFileError,
    is_valid_currency,
    load_rates,
    parse_iso_date,
)

EXIT_ENVIRONMENT = 1
EXIT_USAGE = 2


class QuoteError(Exception):
    """A quote lookup failed; ``exit_code`` is the CLI status to report (FR-004)."""

    exit_code: int = 1


class UnknownCurrency(QuoteError):
    """A requested currency has no rows in the rate file (exit 5)."""

    exit_code = 5


class MissingDate(QuoteError):
    """A requested currency has no row on the requested date (exit 4)."""

    exit_code = 4


def quote_lines(
    rates: Sequence[Rate], day: datetime.date, currencies: Sequence[str]
) -> list[str]:
    """Return one ``DATE CUR RATE`` line per currency, in argument order.

    Unknown currencies are reported before missing dates, and nothing is returned
    unless every requested quote resolves, so a failure never produces partial output.
    """
    known = {rate.currency for rate in rates}
    for currency in currencies:
        if currency not in known:
            raise UnknownCurrency(f"no rates for {currency} in the rate file")

    by_pair = {(rate.date, rate.currency): rate.rate for rate in rates}
    lines: list[str] = []
    for currency in currencies:
        rate_text = by_pair.get((day, currency))
        if rate_text is None:
            raise MissingDate(f"no {currency} rate on {day.isoformat()}")
        lines.append(f"{day.isoformat()} {currency} {rate_text}\n")
    return lines


def _write_stdout(text: str) -> None:
    """Write ``text`` with LF line endings on every platform (FR-003)."""
    sys.stdout.flush()
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.flush()


def _date_argument(text: str) -> datetime.date:
    parsed = parse_iso_date(text)
    if parsed is None:
        raise argparse.ArgumentTypeError(
            f"invalid DATE {text!r}: expected a calendar date as YYYY-MM-DD"
        )
    return parsed


def _currency_argument(text: str) -> str:
    if not is_valid_currency(text):
        raise argparse.ArgumentTypeError(
            f"invalid CUR {text!r}: expected three uppercase ASCII letters"
        )
    return text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fxrates.py",
        description="Quote euro exchange rates by date from a local CSV file.",
    )
    parser.add_argument(
        "--data",
        required=True,
        metavar="FILE",
        help="UTF-8 CSV rate file with the header date,currency,rate",
    )
    subcommands = parser.add_subparsers(
        dest="command", metavar="COMMAND", required=True
    )
    quote = subcommands.add_parser(
        "quote", help="print the euro rate of one or more currencies on a date"
    )
    quote.add_argument("date", metavar="DATE", type=_date_argument)
    quote.add_argument(
        "currencies", metavar="CUR", nargs="+", type=_currency_argument
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    if not require_environment():
        return EXIT_ENVIRONMENT

    args = build_parser().parse_args(argv)

    try:
        rates = load_rates(args.data)
    except RateFileError as exc:
        print(f"fxrates: {exc}", file=sys.stderr)
        return exc.exit_code

    if args.command == "quote":
        try:
            lines = quote_lines(rates, args.date, args.currencies)
        except QuoteError as exc:
            print(f"fxrates: {exc}", file=sys.stderr)
            return exc.exit_code
        _write_stdout("".join(lines))
        return 0

    print(f"fxrates: unknown command {args.command!r}", file=sys.stderr)
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
