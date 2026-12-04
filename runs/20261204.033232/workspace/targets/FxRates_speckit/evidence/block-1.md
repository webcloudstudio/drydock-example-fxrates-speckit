# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 9169
- execution id: 20261204.033501.425Z-372cb4e0

## Stories built
- 001-dated-quotes foundation (001-dated-quotes-foundation) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1735)
- implements: speckit/001-dated-quotes-foundation.md (SP 3902)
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
- RED: 558b2aa0-d2dd-58c9-840d-9fd30348660e (speckit/001-dated-quotes-foundation.md)
  intent: Intent: The entry point exposes the `--data` option and the `quote` subcommand, as FR-001 and T001 require.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "558b2aa0-d2dd-58c9-840d-9fd30348660e.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 8f19644e-313a-553b-bf44-39264d9cd4fc (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A command without a subcommand exits 2 with empty standard output and a stderr diagnostic, as FR-005 requires.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "8f19644e-313a-553b-bf44-39264d9cd4fc.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: cd2f0f78-cb75-5b4a-8eb2-23fca77b46ca (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A command without `--data` exits 2 with empty standard output and a stderr diagnostic, as FR-001 and FR-005 require.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "cd2f0f78-cb75-5b4a-8eb2-23fca77b46ca.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: a3b0f31d-f652-5c56-b39b-19cea8b04793 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: DATE values that are not `YYYY-MM-DD` exit 2 with empty standard output, as FR-001 and T003 require. The `invalid choice` guard keeps a missing `quote` subcommand from passing as a usage error.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a3b0f31d-f652-5c56-b39b-19cea8b04793.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 79537cdb-82a8-517c-aaf1-e0a79ce35cb7 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: DATE must be a valid calendar date, so leap day 2024-02-29 is accepted and 2025-02-29 exits 2, per FR-001 and T003.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "79537cdb-82a8-517c-aaf1-e0a79ce35cb7.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: a82bf0cf-5d18-53ec-8c3e-677a7617e98e (speckit/001-dated-quotes-foundation.md)
  intent: Intent: CUR must be exactly three uppercase ASCII letters, so lowercase, wrong length, digits, spaces and non-ASCII letters exit 2 per FR-001 and T003.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a82bf0cf-5d18-53ec-8c3e-677a7617e98e.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: c6ac331e-5ebe-5de6-bc93-ac2a96e03963 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A CUR of three uppercase ASCII letters is accepted, the positive side of FR-001's closed CUR definition as checked by T003.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c6ac331e-5ebe-5de6-bc93-ac2a96e03963.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: c69b7f2d-030b-5d5c-98c9-4e6903304a19 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE that does not exist exits 1 with empty standard output and a stderr diagnostic, as FR-005 and T002 require.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c69b7f2d-030b-5d5c-98c9-4e6903304a19.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 45d2c65f-f1cf-53a1-8595-408b161e7eff (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE whose header is not exactly `date,currency,rate` exits 3 with empty standard output, as FR-002, FR-005 and T002 require.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "45d2c65f-f1cf-53a1-8595-408b161e7eff.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: 1ae41ad9-1c24-5e79-aa04-4cf2afa88ce8 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A row with an invalid ISO date or the wrong field count makes FILE malformed and exits 3, per FR-002, FR-005 and T002.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "1ae41ad9-1c24-5e79-aa04-4cf2afa88ce8.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing
- RED: ffb6b600-5f99-5e69-b266-47b45455e5f0 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE with the exact header and rows in any order is not rejected by the reader, the positive side of FR-002 and T002.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "ffb6b600-5f99-5e69-b266-47b45455e5f0.py", line 2, in <module>
        assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: fxrates.py is missing

## Post-build programmatic acceptance
- PASS: 558b2aa0-d2dd-58c9-840d-9fd30348660e (speckit/001-dated-quotes-foundation.md)
  intent: Intent: The entry point exposes the `--data` option and the `quote` subcommand, as FR-001 and T001 require.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8f19644e-313a-553b-bf44-39264d9cd4fc (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A command without a subcommand exits 2 with empty standard output and a stderr diagnostic, as FR-005 requires.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: cd2f0f78-cb75-5b4a-8eb2-23fca77b46ca (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A command without `--data` exits 2 with empty standard output and a stderr diagnostic, as FR-001 and FR-005 require.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a3b0f31d-f652-5c56-b39b-19cea8b04793 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: DATE values that are not `YYYY-MM-DD` exit 2 with empty standard output, as FR-001 and T003 require. The `invalid choice` guard keeps a missing `quote` subcommand from passing as a usage error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 79537cdb-82a8-517c-aaf1-e0a79ce35cb7 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: DATE must be a valid calendar date, so leap day 2024-02-29 is accepted and 2025-02-29 exits 2, per FR-001 and T003.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a82bf0cf-5d18-53ec-8c3e-677a7617e98e (speckit/001-dated-quotes-foundation.md)
  intent: Intent: CUR must be exactly three uppercase ASCII letters, so lowercase, wrong length, digits, spaces and non-ASCII letters exit 2 per FR-001 and T003.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c6ac331e-5ebe-5de6-bc93-ac2a96e03963 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A CUR of three uppercase ASCII letters is accepted, the positive side of FR-001's closed CUR definition as checked by T003.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c69b7f2d-030b-5d5c-98c9-4e6903304a19 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE that does not exist exits 1 with empty standard output and a stderr diagnostic, as FR-005 and T002 require.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 45d2c65f-f1cf-53a1-8595-408b161e7eff (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE whose header is not exactly `date,currency,rate` exits 3 with empty standard output, as FR-002, FR-005 and T002 require.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1ae41ad9-1c24-5e79-aa04-4cf2afa88ce8 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A row with an invalid ISO date or the wrong field count makes FILE malformed and exits 3, per FR-002, FR-005 and T002.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ffb6b600-5f99-5e69-b266-47b45455e5f0 (speckit/001-dated-quotes-foundation.md)
  intent: Intent: A FILE with the exact header and rows in any order is not rejected by the reader, the positive side of FR-002 and T002.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the existing state before writing anything.The directory holds only `pyproject.toml` (no dependencies) and a git repo. Next I'll read the startup check helper and the acceptance runner to see how the criteria execute.The Python foundation contract applies here: copy the startup check into the app, keep the test command `pytest -q`, and use `uv` for dependencies. The `COMPASS.md` file is listed as missing, so I have no persisted write-authorization guardrail. This step only creates the application's own root files, and I'll note that in the summary.

Now I'll copy the startup check and write the reader module.I imported `InvalidOperation` without using it, so I'll remove that before moving on.Next, the CLI entry point: argument parsing with DATE/CUR validation (T001, T003), file loading through the shared reader, and a `quote` dispatch that stops at the reader. The lookup itself belongs to T004.Now I'll add the test runner setup through `uv`, as the stack requires, plus a `.gitignore` so `.venv/` stays out of Git.pytest 9.2.0 installed into `.venv` and the lock file was written. Now I'll add the pytest path config and `.gitignore`.Now the test suite. Reader and validators are checked by reading back return values and exceptions. CLI cases check exit codes, empty stdout, and a non-empty stderr diagnostic, not message wording.Now I'll run the project test command and the CLI checks the acceptance criteria describe.All 63 tests pass and `--help` lists `--data` and `quote`. Next I'll run the declared acceptance criteria as written, extracting each block from the blueprint into a scratch directory outside the application and running it through the Drydock runner.All 11 declared criteria exit 0 under the runner. I'll clean up the scratch directory and confirm which files changed.The foundation block is built: the CLI parses `--data` and `quote` with DATE and CUR validation, and the shared reader loads and validates rate files. All 11 declared acceptance criteria pass and the project suite is green (63 tests).

**Checks run**
- `pytest -q` in `.venv`: 63 passed.
- Each declared acceptance criterion, extracted from the blueprint into a scratch directory and run through `Rigging/.../acceptance/runner.py`: all 11 exit 0.
- `fxrates.py --help` exits 0 and lists `--data` and `quote`.

**Choices I made**
- **`quote` is a stub.** The lookup belongs to T004, so after the reader loads the file, `quote` writes a diagnostic to stderr and exits 70. The "valid file is not rejected" criterion passes because the reader accepts the file, not because quoting works. Replacing the stub is the T004 block's job.
- **Rate validation is stricter than the spec states.** A rate must be plain decimal notation (`1.0299`, `162.40`) and greater than zero. Negative, zero, or exponent forms (`1e3`) are malformed (exit 3). The spec doesn't say this, so it's worth confirming.
- **Duplicate date and currency pairs exit 3.** FR-002 says a pair appears at most once, so I treated a repeat as malformed.
- **Currency codes in the file must match the CUR rule.** A row with `usd` is malformed.
- **Dependencies and config.** I added pytest as a dev dependency through `uv add --dev`, which wrote `uv.lock` and created `.venv/`. I also added a `[tool.pytest.ini_options]` section and a `.gitignore` covering `.venv/`, `__pycache__/`, `.pytest_cache/`, and `.env`.
- **Startup check.** I copied `check_environment.py` into the application and call it at startup. The rule says to copy it in, but nothing here needs a third-party import yet.

**Gaps you should know about**
- **`COMPASS.md` was listed as missing.** I had no persisted write-authorization guardrail. My writes stayed inside the application's own root and `tests/`, and I touched nothing outside it.
- **The entry point is not a `.venv`-selecting launcher.** The Python contract asks root executables to select `.venv/bin/python`. I left `fxrates.py` as the spec's `python fxrates.py` form, since there are no third-party imports yet. Launchers in `bin/` are still to do.
- **Nothing was committed.** Git status shows the changes in the working tree, per the build rules.

Files changed:
- `fxrates.py` (new)
- `fxrates_data.py` (new)
- `check_environment.py` (new, copied from Rigging)
- `tests/test_foundation.py` (new)
- `pyproject.toml` (modified)
- `uv.lock` (new)
- `.gitignore` (new)

<blueprint-decisions>
[{"spec":"001-dated-quotes-foundation.md","severity":"Material","subject":"quote subcommand before lookup exists (T004)","decision":"Options were: implement the full quote lookup now, or stop after the reader and exit with a non-zero status. I stopped after the reader and exit 70 with a stderr diagnostic, because the lookup and its exit 4/5 paths belong to the T004 step. The valid-file acceptance criterion passes because the reader accepts the file. Is that acceptable, or should the lookup land in this block?"},{"spec":"001-dated-quotes-foundation.md","severity":"Low","subject":"Rate field and duplicate-pair validation","decision":"The spec does not define rate syntax or duplicate handling. I accept plain decimals greater than zero (e.g. 1.0299, 162.40), reject negative, zero, or exponent forms, and treat a repeated date and currency pair as malformed (exit 3). Should any of these loosen?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- fxrates.py
- fxrates_data.py
- check_environment.py
- tests/test_foundation.py
- pyproject.toml
- uv.lock
- .gitignore

SUMMARY:
Built the 001-dated-quotes foundation (T001–T003). `fxrates.py` provides the argparse entry point with required `--data FILE` and a required `quote DATE CUR [CUR ...]` subcommand, with DATE and CUR validated at parse time (exit 2). `fxrates_data.py` provides the shared rate-file reader (header check, row validation, exit 1 for unreadable, exit 3 for malformed). The `quote` lookup is intentionally a stub that exits 70 after the reader succeeds; it belongs to T004. Verified: `pytest -q` 63 passed; all 11 declared acceptance criteria exit 0 under the Drydock runner.

BLOCKERS:
- COMPASS.md was listed as missing, so no persisted write-authorization guardrail was available; writes were confined to the application root and `tests/`.
