# FxRates

`fxrates.py` quotes euro exchange rates for one or more currencies on a date, using a
local CSV rate file. It uses only the Python 3.11 standard library and never downloads data.

## Usage

```text
python fxrates.py --data FILE quote DATE CUR [CUR ...]
```

- `--data FILE` names the rate file. It is required.
- `DATE` is a valid calendar date in `YYYY-MM-DD` form.
- `CUR` is a currency code of exactly three uppercase ASCII letters, such as `USD` or `JPY`.
  One or more currencies may be given.

Example:

```text
$ python fxrates.py --data rates.csv quote 2025-01-06 JPY USD
2025-01-06 JPY 162.40
2025-01-06 USD 1.0310
```

## Output

For each `CUR`, in argument order, the command writes one line:

```text
DATE CUR RATE
```

Fields are separated by single spaces and each line ends with a newline. `RATE` is printed
exactly as written in the rate file, so `1.50000` stays `1.50000`.

## Rate file format

- The file is UTF-8 encoded CSV.
- The first line is the header `date,currency,rate`.
- Each following row holds an ISO date (`YYYY-MM-DD`), a currency code, and a rate in units of
  that currency per one euro.
- Rows may appear in any order.
- A date and currency pair may appear at most once.

Example `rates.csv`:

```text
date,currency,rate
2025-01-03,USD,1.0299
2025-01-06,JPY,162.40
2025-01-06,USD,1.0310
```

## Exit codes

If any requested quote fails, nothing is written to standard output. A diagnostic is written
to standard error instead.

| Exit code | Condition |
|-----------|-----------|
| 0 | Success. All requested quotes were printed. |
| 1 | The rate file is missing or unreadable. |
| 2 | Usage error: missing subcommand or `--data`, an invalid DATE, or an invalid CUR. |
| 3 | The rate file is malformed (wrong header, bad row, duplicate date and currency pair, or not UTF-8). |
| 4 | No row exists for a requested currency on the requested date. |
| 5 | The rate file has no rows at all for a requested currency. |

When a currency is unknown to the file (exit 5), it is reported before any missing date (exit 4).

## Running the tests

```text
pytest -q
```
