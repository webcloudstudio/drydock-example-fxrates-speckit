# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 9317
- execution id: 20261204.135010.985Z-c67d1280

## Stories built
- 001-dated-quotes foundation (001-dated-quotes-foundation) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1735)
- implements: speckit/001-dated-quotes-foundation.md (SP 4050)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Build directory changes
- .gitignore
- check_environment.py
- fxrates.py
- fxrates_data.py
- pyproject.toml
- tests/test_foundation.py
- uv.lock

## Pre-build acceptance observation
- RED: 77f7524f-ee1b-57bf-9cb2-495274d710d2 (speckit/001-dated-quotes-foundation.md)
  intent: Measures FR-005 and T001: running `fxrates.py --data FILE` with no subcommand is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "77f7524f-ee1b-57bf-9cb2-495274d710d2.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 5226a50e-c27c-5db9-ac91-1ba719c3539c (speckit/001-dated-quotes-foundation.md)
  intent: Measures FR-001 and FR-005: a `quote` invocation without `--data` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5226a50e-c27c-5db9-ac91-1ba719c3539c.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 9b67af7b-ab82-5bab-80a8-20108382cd94 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002 and FR-005: a `--data` FILE that does not exist makes the program exit 1 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9b67af7b-ab82-5bab-80a8-20108382cd94.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: d47f545e-e81a-5afe-a5f4-b245f44ba237 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002, FR-002 and FR-005: a FILE whose first line is not `date,currency,rate` is malformed, so the program exits 3 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d47f545e-e81a-5afe-a5f4-b245f44ba237.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 945d2a7e-6357-5c0e-bcb9-532424541283 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002, FR-002 and FR-005: a data row that holds only two fields instead of date, currency and rate makes FILE malformed, so the program exits 3 even though the requested pair is otherwise valid.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "945d2a7e-6357-5c0e-bcb9-532424541283.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 8b9a2c85-d7cb-5b6c-b6db-266bb6af203a (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003, FR-001 and FR-005: DATE must be a valid `YYYY-MM-DD` calendar date, so each non-padded, wrongly separated or calendar-invalid value (including 2025-02-29, which is not a leap day) exits 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8b9a2c85-d7cb-5b6c-b6db-266bb6af203a.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: c9da7e2a-0d29-55bf-94a9-7b91663c752e (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: a leap day (2024-02-29) and an ordinary valid date are accepted by DATE validation, so the program does not exit 2 for them; only the status is measured here because quote output belongs to a later node.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c9da7e2a-0d29-55bf-94a9-7b91663c752e.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: db6ec6dd-46c3-5e41-8b11-8dc5d473b686 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: CUR must be exactly three uppercase ASCII letters, so lowercase, too short, too long, digit-containing and non-ASCII values each exit 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "db6ec6dd-46c3-5e41-8b11-8dc5d473b686.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 6390dd73-c16d-518c-b7ec-1437ca8ca9d9 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: a three-uppercase-ASCII-letter code (USD) is accepted by CUR validation, so the program does not exit 2 for it; only the status is measured here because quote output belongs to a later node.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6390dd73-c16d-518c-b7ec-1437ca8ca9d9.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 1414ff2d-a37f-52ad-a4ad-011579b02b78 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T001 and FR-005: a subcommand other than `quote` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/fxrates.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1414ff2d-a37f-52ad-a4ad-011579b02b78.py", line 7, in <module>
        assert os.path.isfile(entry), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing

## Post-build programmatic acceptance
- PASS: 77f7524f-ee1b-57bf-9cb2-495274d710d2 (speckit/001-dated-quotes-foundation.md)
  intent: Measures FR-005 and T001: running `fxrates.py --data FILE` with no subcommand is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5226a50e-c27c-5db9-ac91-1ba719c3539c (speckit/001-dated-quotes-foundation.md)
  intent: Measures FR-001 and FR-005: a `quote` invocation without `--data` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9b67af7b-ab82-5bab-80a8-20108382cd94 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002 and FR-005: a `--data` FILE that does not exist makes the program exit 1 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d47f545e-e81a-5afe-a5f4-b245f44ba237 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002, FR-002 and FR-005: a FILE whose first line is not `date,currency,rate` is malformed, so the program exits 3 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 945d2a7e-6357-5c0e-bcb9-532424541283 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T002, FR-002 and FR-005: a data row that holds only two fields instead of date, currency and rate makes FILE malformed, so the program exits 3 even though the requested pair is otherwise valid.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8b9a2c85-d7cb-5b6c-b6db-266bb6af203a (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003, FR-001 and FR-005: DATE must be a valid `YYYY-MM-DD` calendar date, so each non-padded, wrongly separated or calendar-invalid value (including 2025-02-29, which is not a leap day) exits 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c9da7e2a-0d29-55bf-94a9-7b91663c752e (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: a leap day (2024-02-29) and an ordinary valid date are accepted by DATE validation, so the program does not exit 2 for them; only the status is measured here because quote output belongs to a later node.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db6ec6dd-46c3-5e41-8b11-8dc5d473b686 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: CUR must be exactly three uppercase ASCII letters, so lowercase, too short, too long, digit-containing and non-ASCII values each exit 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6390dd73-c16d-518c-b7ec-1437ca8ca9d9 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T003 and FR-001: a three-uppercase-ASCII-letter code (USD) is accepted by CUR validation, so the program does not exit 2 for it; only the status is measured here because quote output belongs to a later node.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1414ff2d-a37f-52ad-a4ad-011579b02b78 (speckit/001-dated-quotes-foundation.md)
  intent: Measures T001 and FR-005: a subcommand other than `quote` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Dependencies are set up through `uv`. Now I'll write the application files, starting with the shared reader.Now the CLI entry point with argument validation and the `quote` dispatch.Small fix so stdout uses LF on every platform, as the spec requires, then I'll copy the environment check and add config.Now the test suite, covering the declared acceptance behaviors plus the reader and quote edge cases.All 42 tests pass. The "file changed on disk" note is from my own `sed` removing an unused `import os`, so the current content is correct. Next I'll check the CLI by hand and confirm the git state.The `-I` failure is from my own isolated-mode invocation, which drops the script's directory from `sys.path`. I'll confirm the normal invocation from another directory works.The system `/usr/bin/python3` is older than 3.11, and the startup check correctly rejects it. I'll verify from an unrelated directory with the project interpreter instead.RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- .gitignore
- check_environment.py
- fxrates.py
- fxrates_data.py
- tests/test_foundation.py
- uv.lock

SUMMARY:
- **Entry point (`fxrates.py`):** argparse CLI with required `--data FILE` and a required subcommand. `quote DATE CUR [CUR ...]` validates DATE as a strict `YYYY-MM-DD` calendar date and CUR as three uppercase ASCII letters. Invalid input exits 2 through argparse.
- **Shared reader (`fxrates_data.py`):** `load_rates` checks the `date,currency,rate` header and validates each row. Missing or unreadable files exit 1. Malformed content (wrong header, empty file, wrong field count, invalid row date or currency, empty rate, duplicate pair, non-UTF-8) exits 3.
- **Quote:** all currencies are checked before any output. Unknown currencies exit 5 before missing dates exit 4. Output is written only on success, one `DATE CUR RATE` line per currency in argument order, with the rate text unchanged.
- **Python foundation:** `check_environment.py` is copied in and `require_environment()` runs at startup. Dependencies are declared through `uv`: pytest is in the dev group, `uv.lock` is generated, and `.venv/` is created and gitignored. The `[tool.pytest.ini_options]` section sets `pythonpath` so `pytest -q` runs from the root.
- **Tests:** `tests/test_foundation.py` has 42 tests. They cover every declared acceptance behavior plus the edge cases. CLI tests check exit status, exact stdout read back, and non-empty stderr. The `.venv` run passed 42/42, and `uv lock --check` is clean.
- **Verification:** I ran `pytest -q` from the project venv and invoked the CLI from an unrelated directory with the project interpreter. I did not run the 11 acceptance scripts through the Drydock runner. The tests use the same invocations and expected exit codes, but the runner's verdict is still pending.

Choices I made, so you can redirect them:
- **Quote lookup is implemented in this step.** The acceptance check for valid DATE and CUR requires exit 0, 4 or 5, and a stub would not honestly meet that. The lookup overlaps T004 and the US1 tests (T005), which are later nodes.
- **Strict file validation beyond the header.** I treat duplicate pairs, invalid currency codes, invalid dates in rows, and empty rate fields as malformed (exit 3). I also treat blank lines as malformed. The spec implies these but does not state them outright.
- **No `bin/` launchers.** The python.md launcher rule (select `.venv/bin/python`) applies to `bin/` launchers, and none exist in this block. `fxrates.py` is run as `python fxrates.py`, as the spec states.
- **Startup check failure exits 1.** The spec does not define an exit code for a broken environment.

<blueprint-decisions>
[{"spec":"001-dated-quotes-foundation.md","severity":"Low","subject":"Quote lookup implemented in foundation node","decision":"The valid-date and valid-currency acceptance checks require exit 0, 4 or 5, so the foundation node implements the single-currency lookup and output, which overlaps T004. Alternative was a stub returning a non-listed code, which would fail the acceptance check. Is it acceptable to keep the lookup here, or should it move to the US1 node on replan?"},{"spec":"001-dated-quotes-foundation.md","severity":"Low","subject":"Strict row validation in the shared reader","decision":"Duplicate date/currency pairs, invalid currency codes or dates in rows, empty rate fields, and blank lines are treated as malformed (exit 3). The spec states the at-most-once pair rule but not these failure modes. Is this strictness acceptable?"}]
</blueprint-decisions>
