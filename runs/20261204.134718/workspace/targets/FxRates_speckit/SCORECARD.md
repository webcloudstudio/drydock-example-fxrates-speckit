# Scorecard: FxRates_speckit

## Specification

> **NOT YET RUN**
> drydock score spec FxRates_speckit

## Acceptance

> **PASSED**
> drydock score ac FxRates_speckit · 2026-12-04T13:53:26.740+00:00

PASS 14   FAIL 0   UNVERIFIED 0   PREPASSED 22   (36 AC total)

## Build

> **RECORDED**
> drydock score build FxRates_speckit

Blocks: 4   Repaired: 0   Failed: 0
Tokens: 634,832 (cached 608,964, output 25,828)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release FxRates_speckit · 2026-12-04T13:54:14.469+00:00

- Verdict: PASSED

FxRates_speckit: PASSED — 7 of 7

  001-dated-quotes/FR-001  MET       fxrates.py build_parser(): --data required=True; quote subparser takes DATE then CUR nargs='+'; fxrates.py _date_argument()/_currency_argument() reject invalid input via argparse (exit 2); fxrates_data.py parse_iso_date(): strict regex plus dt.date.fromisoformat, so non-leap 02-29 and 02-30 are rejected; fxrates_data.py is_currency_code(): fullmatch [A-Z]{3}; probe: 'quote 2025-01-03 USD' -> rc 0, '2025-01-03 USD 1.0299\n'; probe: 'quote 2025-01-06 JPY USD' -> rc 0, JPY line then USD line; reversed order also honored; probe: 15 usage-error variants (missing subcommand, missing --data, bad date/CUR, no CUR) -> rc 2, empty stdout, non-empty stderr
  001-dated-quotes/FR-002  MET       fxrates_data.py load_rates(): HEADER check, UTF-8 open, csv.reader; fxrates_data.py _parse_row(): 3 fields, ISO date, currency code, non-empty rate; fxrates_data.py load_rates(): duplicate (date, currency) key raises malformed (exit 3); probe: duplicate pair file -> rc 3, empty stdout, stderr diagnostic; probe: wrong header file -> rc 3; short row -> rc 3; probe: unsorted rows file (2025-01-06 before 2025-01-03) -> rc 0 with correct quotes
  001-dated-quotes/FR-003  MET       fxrates.py quote(): lines.append(f"{date.isoformat()} {cur} {rate.rate}"); fxrates.py run(): writes each line with '\n'; fxrates_data.py Rate.rate stores rate_text unmodified; probe: rates file with 1.50000 -> '2025-01-03 USD 1.50000\n'; EUR 1.0 -> '2025-01-03 EUR 1.0\n'; probe: argument order honored for both orderings
  001-dated-quotes/FR-004  MET       fxrates.py quote(): unknown-currency check runs over all currencies before the lookup loop; probe: 'quote 2025-01-03 XYZ' -> rc 5, stdout '', stderr 'no rows in rate file for currency XYZ'; probe: 'quote 2025-01-04 USD' -> rc 4, stdout '', stderr 'no rate for USD on 2025-01-04'; probe: 'quote 2025-01-04 USD XYZ' -> rc 5 (unknown reported before missing date); probe: 'quote 2025-01-03 XYZ USD' -> rc 5; probe: 'quote 2025-01-04 USD JPY' where USD is missing -> rc 4, stdout empty (no partial output)
  001-dated-quotes/FR-005  MET       fxrates_data.py load_rates(): FileNotFoundError and OSError map to exit 1; UnicodeDecodeError, csv.Error, header, row and duplicate errors map to exit 3; fxrates.py run(): RateFileError/QuoteError print to stderr and return exc.exit_code; stdout written only after success; probe: --data does-not-exist.csv -> rc 1, stdout '', stderr 'rate file not found'; probe: --data on a directory -> rc 1, 'Is a directory'; probe: chmod 000 file, run as owner barlo -> rc 1, stdout empty, stderr 'Permission denied'; probe: non-UTF-8 (latin-1) file -> rc 3, stderr 'not valid UTF-8'; probe: 15 usage-error cases -> rc 2 with empty stdout and non-empty stderr
  001-dated-quotes/SC-001  MET       fxrates_data.py _parse_row(): rate_text stored as read, no float conversion; fxrates.py quote(): prints rate.rate verbatim; probe: 1.50000 quoted as '1.50000'; 1.0 quoted as '1.0'
  001-dated-quotes/SC-002  MET       fxrates.py: no time, randomness or ordering from sets reaches output (currencies is a frozenset, but output follows argument order); probe: 'quote 2025-01-06 JPY USD' run twice -> identical stdout '2025-01-06 JPY 163.00\n2025-01-06 USD 1.0310\n'

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-dated-quotes/FR-001 | behavioral | The CLI form is `python fxrates.py --data FILE quote DATE CUR [CUR ...]`. DATE is `YYYY-MM-DD` and a valid calendar date. CUR is three uppercase ASCII letters. | MET | fxrates.py build_parser(): --data required=True; quote subparser takes DATE then CUR nargs='+'; fxrates.py _date_argument()/_currency_argument() reject invalid input via argparse (exit 2); fxrates_data.py parse_iso_date(): strict regex plus dt.date.fromisoformat, so non-leap 02-29 and 02-30 are rejected; fxrates_data.py is_currency_code(): fullmatch [A-Z]{3}; probe: 'quote 2025-01-03 USD' -> rc 0, '2025-01-03 USD 1.0299\n'; probe: 'quote 2025-01-06 JPY USD' -> rc 0, JPY line then USD line; reversed order also honored; probe: 15 usage-error variants (missing subcommand, missing --data, bad date/CUR, no CUR) -> rc 2, empty stdout, non-empty stderr |
| 001-dated-quotes/FR-002 | behavioral | FILE is UTF-8 CSV with the header `date,currency,rate`. Each row holds an ISO date, a currency code and a rate in units of currency per one euro. Rows may appear in any order. A date and currency pair appears at most once. | MET | fxrates_data.py load_rates(): HEADER check, UTF-8 open, csv.reader; fxrates_data.py _parse_row(): 3 fields, ISO date, currency code, non-empty rate; fxrates_data.py load_rates(): duplicate (date, currency) key raises malformed (exit 3); probe: duplicate pair file -> rc 3, empty stdout, stderr diagnostic; probe: wrong header file -> rc 3; short row -> rc 3; probe: unsorted rows file (2025-01-06 before 2025-01-03) -> rc 0 with correct quotes |
| 001-dated-quotes/FR-003 | behavioral | For each CUR, in argument order, the CLI writes `DATE CUR RATE` separated by single spaces and followed by LF. RATE is the rate field exactly as written in FILE. | MET | fxrates.py quote(): lines.append(f"{date.isoformat()} {cur} {rate.rate}"); fxrates.py run(): writes each line with '\n'; fxrates_data.py Rate.rate stores rate_text unmodified; probe: rates file with 1.50000 -> '2025-01-03 USD 1.50000\n'; EUR 1.0 -> '2025-01-03 EUR 1.0\n'; probe: argument order honored for both orderings |
| 001-dated-quotes/FR-004 | behavioral | A currency with no rows in FILE exits 5. A requested currency with no row on DATE exits 4. Unknown currencies are reported before missing dates. Either failure writes nothing to standard output. | MET | fxrates.py quote(): unknown-currency check runs over all currencies before the lookup loop; probe: 'quote 2025-01-03 XYZ' -> rc 5, stdout '', stderr 'no rows in rate file for currency XYZ'; probe: 'quote 2025-01-04 USD' -> rc 4, stdout '', stderr 'no rate for USD on 2025-01-04'; probe: 'quote 2025-01-04 USD XYZ' -> rc 5 (unknown reported before missing date); probe: 'quote 2025-01-03 XYZ USD' -> rc 5; probe: 'quote 2025-01-04 USD JPY' where USD is missing -> rc 4, stdout empty (no partial output) |
| 001-dated-quotes/FR-005 | behavioral | A missing or unreadable FILE exits 1. A malformed FILE exits 3. A usage error, including a missing subcommand, a missing `--data`, an invalid DATE or an invalid CUR, exits 2. Every failure writes empty standard output and a diagnostic to standard error. | MET | fxrates_data.py load_rates(): FileNotFoundError and OSError map to exit 1; UnicodeDecodeError, csv.Error, header, row and duplicate errors map to exit 3; fxrates.py run(): RateFileError/QuoteError print to stderr and return exc.exit_code; stdout written only after success; probe: --data does-not-exist.csv -> rc 1, stdout '', stderr 'rate file not found'; probe: --data on a directory -> rc 1, 'Is a directory'; probe: chmod 000 file, run as owner barlo -> rc 1, stdout empty, stderr 'Permission denied'; probe: non-UTF-8 (latin-1) file -> rc 3, stderr 'not valid UTF-8'; probe: 15 usage-error cases -> rc 2 with empty stdout and non-empty stderr |
| 001-dated-quotes/SC-001 | outcome | Every quote equals the rate text in the data file byte for byte. | MET | fxrates_data.py _parse_row(): rate_text stored as read, no float conversion; fxrates.py quote(): prints rate.rate verbatim; probe: 1.50000 quoted as '1.50000'; 1.0 quoted as '1.0' |
| 001-dated-quotes/SC-002 | outcome | Repeating a command over an unchanged file produces identical output. | MET | fxrates.py: no time, randomness or ordering from sets reaches output (currencies is a frozenset, but output follows argument order); probe: 'quote 2025-01-06 JPY USD' run twice -> identical stdout '2025-01-06 JPY 163.00\n2025-01-06 USD 1.0310\n' |

**Ranked improvements:**
1. The Sea Trial criteria cite specs/001-dated-quotes/spec.md, but that file is not in the tree (git ls-files shows no specs/ entries), so the criteria cannot be traced to a versioned spec. Commit the spec with the build.
2. The governed 'full' gate (baseline.py, 10 checks) does not map to these Sea Trials. Add tests that name each FR/SC id, so a regression in exit codes or stdout discipline is caught by a command, not an assessor probe.
3. SC-001 and SC-002 are deterministic and could each be a command-backed check (byte comparison of output against the file's rate field; two runs diffed) rather than evidence-only.
