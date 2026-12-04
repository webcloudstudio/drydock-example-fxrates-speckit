"""Foundation tests: CLI usage, argument validation, rate-file reading and exit codes.

Each CLI test runs the entry point as a subprocess and checks the exit status, the standard
output read back as text, and the presence of a diagnostic on standard error.
"""

from __future__ import annotations

import datetime as dt
import subprocess
import sys
from pathlib import Path

import pytest

from fxrates import QuoteError, quote
from fxrates_data import RateFileError, load_rates

ROOT = Path(__file__).resolve().parent.parent
ENTRY = ROOT / "fxrates.py"

SAMPLE = "date,currency,rate\n2025-01-03,USD,1.0299\n2025-01-03,JPY,162.40\n2025-01-06,USD,1.0310\n2025-01-06,JPY,163.00\n"


def run_cli(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ENTRY), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=30,
    )


def write(path: Path, content: str) -> Path:
    path.write_text(content, encoding="utf-8", newline="")
    return path


@pytest.fixture
def rates(tmp_path: Path) -> Path:
    return write(tmp_path / "rates.csv", SAMPLE)


def assert_failure(result: subprocess.CompletedProcess[str], code: int) -> None:
    assert result.returncode == code, f"exit {result.returncode}, stderr {result.stderr!r}"
    assert result.stdout == ""
    assert result.stderr.strip() != ""


# --- usage errors (exit 2) -------------------------------------------------------------


def test_missing_subcommand_exits_2(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates)), 2)


def test_missing_data_option_exits_2(tmp_path: Path) -> None:
    assert_failure(run_cli(tmp_path, "quote", "2025-01-03", "USD"), 2)


def test_unknown_subcommand_exits_2(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "frobnicate"), 2)


@pytest.mark.parametrize("date", ["2025-02-29", "2025-02-30", "2025-13-01", "2025-1-3", "2025/01/03", "20250103"])
def test_invalid_date_exits_2(tmp_path: Path, rates: Path, date: str) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", date, "USD"), 2)


@pytest.mark.parametrize("currency", ["usd", "US", "USDX", "US1", "ÜSD"])
def test_invalid_currency_exits_2(tmp_path: Path, rates: Path, currency: str) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-03", currency), 2)


def test_quote_without_currency_exits_2(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-03"), 2)


# --- file errors (exit 1 and 3) ----------------------------------------------------------


def test_missing_file_exits_1(tmp_path: Path) -> None:
    absent = tmp_path / "absent.csv"
    assert_failure(run_cli(tmp_path, "--data", str(absent), "quote", "2025-01-03", "USD"), 1)


def test_directory_as_data_exits_1(tmp_path: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(tmp_path), "quote", "2025-01-03", "USD"), 1)


@pytest.mark.parametrize(
    "content",
    [
        "day,ccy,fx\n2025-01-03,USD,1.0299\n",
        "",
        "date,currency,rate\n2025-01-03,USD,1.0299\n2025-01-03,JPY\n",
        "date,currency,rate\n2025-01-03,USD,1.0299,extra\n",
        "date,currency,rate\n2025-02-30,USD,1.0299\n",
        "date,currency,rate\n2025-01-03,usd,1.0299\n",
        "date,currency,rate\n2025-01-03,USD,\n",
        "date,currency,rate\n2025-01-03,USD,1.0\n2025-01-03,USD,2.0\n",
    ],
    ids=["wrong-header", "empty-file", "short-row", "long-row", "invalid-row-date",
         "invalid-row-currency", "empty-rate", "duplicate-pair"],
)
def test_malformed_file_exits_3(tmp_path: Path, content: str) -> None:
    data = write(tmp_path / "rates.csv", content)
    assert_failure(run_cli(tmp_path, "--data", str(data), "quote", "2025-01-03", "USD"), 3)


def test_non_utf8_file_exits_3(tmp_path: Path) -> None:
    data = tmp_path / "rates.csv"
    data.write_bytes("date,currency,rate\n2025-01-03,USD,\xff\n".encode("latin-1"))
    assert_failure(run_cli(tmp_path, "--data", str(data), "quote", "2025-01-03", "USD"), 3)


# --- valid invocations ----------------------------------------------------------------------


def test_quote_writes_exact_rate_line(tmp_path: Path, rates: Path) -> None:
    result = run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-03", "USD")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 USD 1.0299\n"


def test_quote_preserves_rate_text(tmp_path: Path, rates: Path) -> None:
    result = run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-03", "JPY")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 JPY 162.40\n"


def test_quote_accepts_leap_day(tmp_path: Path) -> None:
    data = write(tmp_path / "rates.csv", "date,currency,rate\n2024-02-29,USD,1.0800\n")
    result = run_cli(tmp_path, "--data", str(data), "quote", "2024-02-29", "USD")
    assert result.returncode == 0
    assert result.stdout == "2024-02-29 USD 1.0800\n"


def test_quote_multiple_currencies_in_argument_order(tmp_path: Path, rates: Path) -> None:
    result = run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-06", "JPY", "USD")
    assert result.returncode == 0
    assert result.stdout.splitlines() == ["2025-01-06 JPY 163.00", "2025-01-06 USD 1.0310"]


def test_quote_rows_in_any_order(tmp_path: Path) -> None:
    data = write(
        tmp_path / "rates.csv",
        "date,currency,rate\n2025-01-06,USD,1.0310\n2025-01-03,JPY,162.40\n2025-01-03,USD,1.0299\n",
    )
    result = run_cli(tmp_path, "--data", str(data), "quote", "2025-01-03", "USD")
    assert result.returncode == 0
    assert result.stdout == "2025-01-03 USD 1.0299\n"


# --- lookup failures (exit 4 and 5) ----------------------------------------------------------


def test_missing_date_exits_4(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-04", "USD"), 4)


def test_unknown_currency_exits_5(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-03", "GBP"), 5)


def test_several_currencies_with_one_missing_pair_write_nothing(tmp_path: Path) -> None:
    data = write(tmp_path / "rates.csv", "date,currency,rate\n2025-01-10,USD,1.0\n2025-01-09,JPY,160\n")
    assert_failure(run_cli(tmp_path, "--data", str(data), "quote", "2025-01-10", "USD", "JPY"), 4)


def test_unknown_currency_reported_before_missing_date(tmp_path: Path, rates: Path) -> None:
    assert_failure(run_cli(tmp_path, "--data", str(rates), "quote", "2025-01-04", "GBP", "USD"), 5)


# --- library level: reader and quote -----------------------------------------------------


def test_load_rates_keeps_rate_text_exactly(rates: Path) -> None:
    table = load_rates(rates)
    rate = table.lookup(dt.date(2025, 1, 3), "JPY")
    assert rate is not None
    assert rate.rate == "162.40"
    assert table.currencies == frozenset({"USD", "JPY"})


def test_load_rates_missing_file_raises_exit_1(tmp_path: Path) -> None:
    with pytest.raises(RateFileError) as info:
        load_rates(tmp_path / "absent.csv")
    assert info.value.exit_code == 1


def test_load_rates_malformed_file_raises_exit_3(tmp_path: Path) -> None:
    data = write(tmp_path / "rates.csv", "day,ccy,fx\n")
    with pytest.raises(RateFileError) as info:
        load_rates(data)
    assert info.value.exit_code == 3


def test_load_rates_reads_same_file_twice_identically(rates: Path) -> None:
    first = load_rates(rates)
    second = load_rates(rates)
    assert first == second


def test_quote_library_returns_lines_in_argument_order(rates: Path) -> None:
    table = load_rates(rates)
    lines = quote(table, dt.date(2025, 1, 6), ["JPY", "USD"])
    assert lines == ["2025-01-06 JPY 163.00", "2025-01-06 USD 1.0310"]


def test_quote_library_raises_missing_date_with_exit_4(rates: Path) -> None:
    with pytest.raises(QuoteError) as info:
        quote(load_rates(rates), dt.date(2025, 1, 4), ["USD"])
    assert info.value.exit_code == 4


def test_quote_library_raises_unknown_currency_with_exit_5(rates: Path) -> None:
    with pytest.raises(QuoteError) as info:
        quote(load_rates(rates), dt.date(2025, 1, 3), ["GBP"])
    assert info.value.exit_code == 5

