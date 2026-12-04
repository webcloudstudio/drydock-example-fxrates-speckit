"""User Story 1 tests: quote one currency on a date (T004, T005).

Each test acts on the CLI or the quote function, then reads the result back: an exit
status, the exact stdout bytes, or the returned lines.
"""

from __future__ import annotations

import datetime
import subprocess
import sys
from pathlib import Path

import pytest

import fxrates
from fxrates import MissingDate, QuoteError, UnknownCurrency, quote_lines
from fxrates_data import Rate

APP_ROOT = Path(__file__).resolve().parent.parent
DAY = datetime.date(2025, 1, 3)


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "fxrates.py", *args],
        cwd=APP_ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )


def write_file(directory: Path, body: str, name: str = "rates.csv") -> Path:
    path = directory / name
    path.write_text(body, encoding="utf-8", newline="")
    return path


def _rates(*rows: tuple[datetime.date, str, str]) -> tuple[Rate, ...]:
    return tuple(Rate(date=d, currency=c, rate=r) for d, c, r in rows)


# --- Exact output (acceptance s1, s2) -------------------------------------------------


def test_quote_usd_prints_exact_line_and_exits_zero(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 USD 1.0299\n"


def test_quote_keeps_trailing_zero_in_rate_text(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,JPY,162.40\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "JPY")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 JPY 162.40\n"


def test_quote_returns_one_line_with_rate_text_unchanged() -> None:
    lines = quote_lines(_rates((DAY, "JPY", "162.40")), DAY, ["JPY"])
    assert lines == ["2025-01-03 JPY 162.40\n"]


def test_quote_output_is_identical_across_repeated_runs(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    first = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    second = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert (first.returncode, first.stdout) == (second.returncode, second.stdout)


def test_quote_finds_the_requested_row_regardless_of_file_order(tmp_path: Path) -> None:
    body = (
        "date,currency,rate\n"
        "2025-01-06,USD,1.0310\n"
        "2025-01-03,USD,1.0299\n"
        "2025-01-06,JPY,161.20\n"
    )
    data = write_file(tmp_path, body)
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 USD 1.0299\n"


def test_quote_uses_the_row_for_the_requested_date_not_a_neighbour(tmp_path: Path) -> None:
    data = write_file(
        tmp_path,
        "date,currency,rate\n2025-01-02,USD,1.0100\n2025-01-03,USD,1.0299\n2025-01-04,USD,1.0500\n",
    )
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert result.stdout == "2025-01-03 USD 1.0299\n"


# --- Missing date, exit 4 (acceptance s3) ---------------------------------------------


def test_quote_missing_date_exits_4_with_empty_stdout(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-04", "USD")
    assert result.returncode == 4
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_quote_lines_raises_missing_date_with_exit_4() -> None:
    with pytest.raises(MissingDate) as info:
        quote_lines(_rates((DAY, "USD", "1.0299")), datetime.date(2025, 1, 4), ["USD"])
    assert info.value.exit_code == 4


# --- Unknown currency, exit 5 (acceptance s4, d1) -------------------------------------


def test_quote_unknown_currency_exits_5_with_empty_stdout(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "GBP")
    assert result.returncode == 5
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_quote_unknown_currency_wins_over_missing_date(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-04", "GBP")
    assert result.returncode == 5
    assert result.stdout == ""


def test_quote_lines_raises_unknown_currency_with_exit_5() -> None:
    with pytest.raises(UnknownCurrency) as info:
        quote_lines(_rates((DAY, "USD", "1.0299")), DAY, ["GBP"])
    assert info.value.exit_code == 5


def test_quote_unknown_currency_is_reported_before_missing_date_for_any_argument() -> None:
    # USD resolves on DAY but GBP is unknown; the unknown currency must win even though
    # the missing-date check would otherwise fire on the earlier argument.
    with pytest.raises(UnknownCurrency):
        quote_lines(_rates((DAY, "USD", "1.0299")), datetime.date(2025, 1, 4), ["USD", "GBP"])


# --- No partial output (edge case) ----------------------------------------------------


def test_quote_writes_nothing_when_a_later_currency_is_missing_its_date(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-10,USD,1.0300\n2025-01-09,JPY,160.00\n")
    result = run_cli("--data", str(data), "quote", "2025-01-10", "USD", "JPY")
    assert result.returncode == 4
    assert result.stdout == ""


def test_quote_lines_returns_nothing_on_failure() -> None:
    rates = _rates((DAY, "USD", "1.0299"))
    with pytest.raises(QuoteError):
        quote_lines(rates, DAY, ["USD", "GBP"])


# --- Exit status is the failure signal (declared negative paths) ----------------------


@pytest.mark.parametrize(
    ("error", "code"),
    [(MissingDate, 4), (UnknownCurrency, 5)],
)
def test_quote_error_classes_carry_their_exit_code(error: type[QuoteError], code: int) -> None:
    assert error.exit_code == code


def test_main_returns_4_for_missing_date(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    assert fxrates.main(["--data", str(data), "quote", "2025-01-04", "USD"]) == 4


def test_main_returns_5_for_unknown_currency(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    assert fxrates.main(["--data", str(data), "quote", "2025-01-03", "GBP"]) == 5


def test_main_returns_0_for_successful_quote(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    assert fxrates.main(["--data", str(data), "quote", "2025-01-03", "USD"]) == 0


# --- Usage and file errors still apply to quote (acceptance d2-d5) --------------------


def test_quote_invalid_calendar_date_exits_2(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-02-30", "USD")
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_quote_lowercase_currency_exits_2(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "usd")
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_quote_missing_file_exits_1(tmp_path: Path) -> None:
    result = run_cli("--data", str(tmp_path / "does-not-exist.csv"), "quote", "2025-01-03", "USD")
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.strip() != ""
