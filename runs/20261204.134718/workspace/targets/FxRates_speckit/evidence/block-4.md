# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 7319
- execution id: 20261204.135245.939Z-215440f1

## Stories built
- 001-dated-quotes polish (001-dated-quotes-polish) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-polish.md (SP 2403)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Build directory changes
- README.md

## Pre-build acceptance observation
- RED: f47e51d3-478c-5396-a149-43d4aed9755e (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the CLI command form required by FR-001 (`--data FILE quote DATE CUR [CUR ...]`).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "f47e51d3-478c-5396-a149-43d4aed9755e.py", line 2, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- RED: 554988fb-f83a-5e05-bdaf-fc787b3e3667 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the data file contract in FR-002 (UTF-8 CSV, header `date,currency,rate`, rows in any order).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "554988fb-f83a-5e05-bdaf-fc787b3e3667.py", line 2, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- RED: c1687cda-d29c-55dd-9339-9ca0620db66d (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the output line `DATE CUR RATE` and that RATE is printed exactly as written (FR-003, SC-001).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c1687cda-d29c-55dd-9339-9ca0620db66d.py", line 2, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- RED: c8a10fb1-3557-5351-818d-a2c8afa2cfdf (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents each exit code from FR-004 and FR-005 (1 missing or unreadable file, 2 usage error, 3 malformed file, 4 missing date, 5 unknown currency).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c8a10fb1-3557-5351-818d-a2c8afa2cfdf.py", line 2, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- GREEN (prepassed): 1b2c8cd5-6e4b-5f90-b954-b7e95cea60f8 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures both sides of the FR-001 closed set (CUR is exactly three uppercase ASCII letters): `USD` is accepted, while `usd`, `US`, `US1` and a non-ASCII `ÜSD` are rejected with exit 2, empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): 60f8a3e7-a3ca-5b34-bf08-0039fce75ff7 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies SC-001 and FR-003 with a rate whose trailing zeros must survive: the output is `DATE CUR RATE` with single spaces and a final LF, and the rate text is byte-identical to the file.
  return code: 0
- GREEN (prepassed): 2a921865-ff9c-5280-a99c-20931466544e (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies SC-002: repeating a multi-currency command over an unchanged file produces identical stdout and exit status.
  return code: 0

## Post-build programmatic acceptance
- PASS: f47e51d3-478c-5396-a149-43d4aed9755e (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the CLI command form required by FR-001 (`--data FILE quote DATE CUR [CUR ...]`).
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 554988fb-f83a-5e05-bdaf-fc787b3e3667 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the data file contract in FR-002 (UTF-8 CSV, header `date,currency,rate`, rows in any order).
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c1687cda-d29c-55dd-9339-9ca0620db66d (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents the output line `DATE CUR RATE` and that RATE is printed exactly as written (FR-003, SC-001).
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c8a10fb1-3557-5351-818d-a2c8afa2cfdf (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies T008 documents each exit code from FR-004 and FR-005 (1 missing or unreadable file, 2 usage error, 3 malformed file, 4 missing date, 5 unknown currency).
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1b2c8cd5-6e4b-5f90-b954-b7e95cea60f8 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures both sides of the FR-001 closed set (CUR is exactly three uppercase ASCII letters): `USD` is accepted, while `usd`, `US`, `US1` and a non-ASCII `ÜSD` are rejected with exit 2, empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 60f8a3e7-a3ca-5b34-bf08-0039fce75ff7 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies SC-001 and FR-003 with a rate whose trailing zeros must survive: the output is `DATE CUR RATE` with single spaces and a final LF, and the rate text is byte-identical to the file.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2a921865-ff9c-5280-a99c-20931466544e (speckit/001-dated-quotes-polish.md)
  intent: Intent: Verifies SC-002: repeating a multi-currency command over an unchanged file produces identical stdout and exit status.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
README is written. Now I'll run the declared acceptance checks against it, plus the existing test suite.RESULT: SUCCESS

FILES CHANGED:
- README.md

SUMMARY:
Created `README.md` to complete T008. It documents the CLI form `python fxrates.py --data FILE quote DATE CUR [CUR ...]`, the argument rules for DATE and CUR, the `DATE CUR RATE` output line with the rate printed exactly as written, and the rate file contract (UTF-8 CSV, header `date,currency,rate`, rows in any order, at most one row per date and currency pair). It also includes an exit code table covering 0 and 1 through 5, and notes that nothing is written to stdout on failure. I did not change any application code.

Checks run in this build directory:
- The four declared acceptance checks (readme-command-form, readme-data-format, readme-output-format, readme-exit-codes) plus the currency-closed-set, exact-rate-text and repeat-identical checks, executed as one script with `.venv/bin/python -I`. All passed.
- `.venv/bin/python -m pytest -q`: 42 passed, exit 0.

BLOCKERS:
- `COMPASS.md` is listed as missing in the job context, so I could not read its write-authorization or protected-path rules. I went ahead because T008 names `README.md` as the target and the only file I touched is that one. Please confirm this is within scope.
