"""Foundation tests: CLI option surface, DATE/CUR validation, and the shared rate-file reader."""

from __future__ import annotations

import datetime
import subprocess
import sys
from pathlib import Path

import pytest

import fxrates
from fxrates import build_parser
from fxrates_data import (
    MalformedRateFile,
    Rate,
    RateFileUnreadable,
    is_valid_currency,
    load_rates,
    parse_iso_date,
)

APP_ROOT = Path(__file__).resolve().parent.parent
VALID_BODY = "date,currency,rate\n2025-01-03,USD,1.0299\n"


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


# --- CLI option surface (T001) -------------------------------------------------------


def test_help_exits_zero() -> None:
    result = run_cli("--help")
    assert result.returncode == 0


def test_parser_reads_back_data_and_quote_subcommand() -> None:
    args = build_parser().parse_args(["--data", "rates.csv", "quote", "2025-01-03", "USD"])
    assert args.data == "rates.csv"
    assert args.command == "quote"


def test_parser_collects_several_currencies_in_argument_order() -> None:
    args = build_parser().parse_args(["--data", "r.csv", "quote", "2025-01-06", "JPY", "USD"])
    assert args.currencies == ["JPY", "USD"]
    assert args.date == datetime.date(2025, 1, 6)


def test_missing_subcommand_exits_2_with_empty_stdout() -> None:
    result = run_cli("--data", "rates.csv")
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_missing_data_exits_2_with_empty_stdout() -> None:
    result = run_cli("quote", "2025-01-03", "USD")
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


# --- DATE validation (T003) ----------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    ["2025-1-3", "25-01-03", "2025/01/03", "20250103", "2025-01-03T00", "", "2025-13-01"],
)
def test_parse_iso_date_rejects_non_iso_text(text: str) -> None:
    assert parse_iso_date(text) is None


def test_parse_iso_date_accepts_leap_day() -> None:
    assert parse_iso_date("2024-02-29") == datetime.date(2024, 2, 29)


def test_parse_iso_date_rejects_non_calendar_date() -> None:
    assert parse_iso_date("2025-02-29") is None


@pytest.mark.parametrize(
    "value", ["2025-1-3", "25-01-03", "2025/01/03", "20250103", "2025-01-03T00", "", "2025-13-01"]
)
def test_cli_rejects_invalid_date_with_exit_2(tmp_path: Path, value: str) -> None:
    data = write_file(tmp_path, VALID_BODY)
    result = run_cli("--data", str(data), "quote", value, "USD")
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_cli_rejects_non_calendar_date_with_exit_2(tmp_path: Path) -> None:
    data = write_file(tmp_path, VALID_BODY)
    result = run_cli("--data", str(data), "quote", "2025-02-29", "USD")
    assert result.returncode == 2
    assert result.stdout == ""


# --- CUR validation (T003) -----------------------------------------------------------


@pytest.mark.parametrize("code", ["USD", "EUR", "JPY", "GBP"])
def test_is_valid_currency_accepts_three_uppercase_letters(code: str) -> None:
    assert is_valid_currency(code) is True


@pytest.mark.parametrize("code", ["usd", "US", "USDX", "US1", "ÜSD", "US ", "U.S", ""])
def test_is_valid_currency_rejects_non_members(code: str) -> None:
    assert is_valid_currency(code) is False


@pytest.mark.parametrize("code", ["usd", "US", "USDX", "US1", "ÜSD", "US ", "U.S"])
def test_cli_rejects_invalid_currency_with_exit_2(tmp_path: Path, code: str) -> None:
    data = write_file(tmp_path, VALID_BODY)
    result = run_cli("--data", str(data), "quote", "2025-01-03", code)
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_cli_accepts_valid_currency_and_date(tmp_path: Path) -> None:
    data = write_file(tmp_path, VALID_BODY)
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    # Reader accepts the file; the lookup itself is not implemented in this block.
    assert result.returncode not in (1, 2, 3)


# --- Shared reader (T002) -------------------------------------------------------------


def test_load_rates_returns_rows_in_file_order_with_rate_text(tmp_path: Path) -> None:
    body = "date,currency,rate\n2025-01-06,USD,1.0\n2025-01-03,JPY,162.40\n"
    rates = load_rates(write_file(tmp_path, body))
    assert rates == (
        Rate(date=datetime.date(2025, 1, 6), currency="USD", rate="1.0"),
        Rate(date=datetime.date(2025, 1, 3), currency="JPY", rate="162.40"),
    )


def test_load_rates_keeps_rate_text_byte_for_byte(tmp_path: Path) -> None:
    rates = load_rates(write_file(tmp_path, "date,currency,rate\n2025-01-03,USD,1.0299\n"))
    assert rates[0].rate == "1.0299"


def test_load_rates_accepts_header_only_file(tmp_path: Path) -> None:
    assert load_rates(write_file(tmp_path, "date,currency,rate\n")) == ()


def test_load_rates_missing_file_raises_exit_1(tmp_path: Path) -> None:
    with pytest.raises(RateFileUnreadable) as info:
        load_rates(tmp_path / "absent.csv")
    assert info.value.exit_code == 1


@pytest.mark.parametrize(
    "body",
    [
        "date,rate,currency\n2025-01-03,1.0299,USD\n",
        "Date,Currency,Rate\n2025-01-03,USD,1.0299\n",
        "",
    ],
)
def test_load_rates_wrong_or_missing_header_raises_exit_3(tmp_path: Path, body: str) -> None:
    with pytest.raises(MalformedRateFile) as info:
        load_rates(write_file(tmp_path, body))
    assert info.value.exit_code == 3


@pytest.mark.parametrize(
    "row",
    [
        "2025-02-30,USD,1.0299",  # not a calendar date
        "2025-01-03,USD",  # too few fields
        "2025-01-03,USD,1.0299,extra",  # too many fields
        "2025-01-03,usd,1.0299",  # currency not three uppercase letters
        "2025-01-03,USD,abc",  # rate is not a number
        "2025-01-03,USD,0",  # rate must be positive
        "2025-01-03,USD,-1.5",  # rate must not be negative
        "2025-01-03,USD,1e3",  # rate uses exponent notation
    ],
)
def test_load_rates_malformed_row_raises_exit_3(tmp_path: Path, row: str) -> None:
    with pytest.raises(MalformedRateFile) as info:
        load_rates(write_file(tmp_path, f"date,currency,rate\n{row}\n"))
    assert info.value.exit_code == 3


def test_load_rates_duplicate_date_currency_pair_raises_exit_3(tmp_path: Path) -> None:
    body = "date,currency,rate\n2025-01-03,USD,1.0299\n2025-01-03,USD,1.0300\n"
    with pytest.raises(MalformedRateFile):
        load_rates(write_file(tmp_path, body))


def test_load_rates_non_utf8_raises_exit_3(tmp_path: Path) -> None:
    path = tmp_path / "rates.csv"
    path.write_bytes(b"date,currency,rate\n2025-01-03,USD,1.0\xff\n")
    with pytest.raises(MalformedRateFile):
        load_rates(path)


def test_cli_missing_file_exits_1_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli("--data", str(tmp_path / "absent.csv"), "quote", "2025-01-03", "USD")
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_cli_wrong_header_exits_3_with_empty_stdout(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,rate,currency\n2025-01-03,1.0299,USD\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert result.returncode == 3
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_cli_malformed_row_exits_3_with_empty_stdout(tmp_path: Path) -> None:
    data = write_file(tmp_path, "date,currency,rate\n2025-02-30,USD,1.0299\n")
    result = run_cli("--data", str(data), "quote", "2025-01-03", "USD")
    assert result.returncode == 3
    assert result.stdout == ""
    assert result.stderr.strip() != ""


def test_main_returns_exit_code_for_reader_failure(tmp_path: Path) -> None:
    assert fxrates.main(["--data", str(tmp_path / "absent.csv"), "quote", "2025-01-03", "USD"]) == 1
