# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 8778
- execution id: 20261204.033731.675Z-c8753d88

## Stories built
- 001-dated-quotes US1: Quote one currency on a date (001-dated-quotes-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-us1.md (SP 3786)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Build directory changes
- fxrates.py
- tests/test_quote.py

## Pre-build acceptance observation
- RED: 2922b9df-6193-562c-96c3-98b89574e352 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-003 and scenario s1: `quote 2025-01-03 USD` on a file with `2025-01-03,USD,1.0299` prints exactly `2025-01-03 USD 1.0299\n` with exit 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmp3puaedx6/rates.csv', 'quote', '2025-01-03', 'USD'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2922b9df-6193-562c-96c3-98b89574e352.py", line 12, in <module>
        assert r.returncode == 0, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- RED: 3bc57a7b-6132-5c77-b764-4d4a36270f7b (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-003 and scenario s2: the rate `162.40` is printed as written, keeping the trailing zero.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmpkdbqzb2a/rates.csv', 'quote', '2025-01-03', 'JPY'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3bc57a7b-6132-5c77-b764-4d4a36270f7b.py", line 12, in <module>
        assert r.returncode == 0, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- RED: 1cc93fa5-c011-568e-a3dd-33f2354c24b6 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and scenario s3: a currency with a row, but no row on the requested date, exits 4 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmpzhikp0j2/rates.csv', 'quote', '2025-01-04', 'USD'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1cc93fa5-c011-568e-a3dd-33f2354c24b6.py", line 12, in <module>
        assert r.returncode == 4, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- RED: 57336c1c-ee57-515e-9a82-dfe62cddcb6c (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and scenario s4: a currency with no rows in the file exits 5 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmp065y7p7x/rates.csv', 'quote', '2025-01-03', 'GBP'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "57336c1c-ee57-515e-9a82-dfe62cddcb6c.py", line 12, in <module>
        assert r.returncode == 5, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- RED: f83d8bdc-ecdd-5713-9605-55fbaca08f75 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004: unknown currencies are reported before missing dates. Here GBP has no rows and the date 2025-01-04 is also absent, so the exit must be 5, not 4.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmpytwv13cj/rates.csv', 'quote', '2025-01-04', 'GBP'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f83d8bdc-ecdd-5713-9605-55fbaca08f75.py", line 12, in <module>
        assert r.returncode == 5, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- RED: 8a76cbdd-f0ca-5185-8af7-c0f2a226b4f0 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and the edge case "No partial output is written when any requested quote fails": when the first currency resolves and the second fails with exit 4, nothing is written to stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmpn_mbro_m/rates.csv', 'quote', '2025-01-10', 'USD', 'JPY'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (tas… (+11 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8a76cbdd-f0ca-5185-8af7-c0f2a226b4f0.py", line 12, in <module>
        assert r.returncode == 4, f"exit {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'
- GREEN (prepassed): ab6386fd-f97f-519c-ac35-543dc88bbfb6 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-005 and FR-001: an invalid calendar date (`2025-02-30`) is a usage error. Exit must be 2 with empty stdout and a non-empty stderr diagnostic.
  return code: 0
- GREEN (prepassed): 28cd1e5d-c152-52c1-9d3e-5d4a96c2acc8 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-001: CUR must be three uppercase ASCII letters. Lowercase `usd` is an invalid CUR, so exit must be 2 with empty stdout.
  return code: 0
- GREEN (prepassed): 555fc2ab-116b-5c2b-95b7-14229a47eb8e (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-005: a missing FILE exits 1 with empty stdout and a diagnostic on stderr. Distinct from exit 2, which the runtime also produces for a missing script, so the entry-file existence assertion comes first.
  return code: 0
- RED: 4398c237-865e-55ec-8d33-dd44ec499a85 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-002 and SC-002: a file with rows in any order must resolve each lookup identically, and repeating the command yields identical output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r1 = CompletedProcess(args=['/home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python', 'fxrates.py', '--data', '/tmp/tmpc8fz2z4t/rates.csv', 'quote', '2025-01-03', 'USD'], returncode=70, stdout='', stderr='fxrates: quote lookup is not implemented yet (task T004)… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4398c237-865e-55ec-8d33-dd44ec499a85.py", line 11, in <module>
        assert r1.returncode == 0, f"exit {r1.returncode}, stderr={r1.stderr!r}"
               ^^^^^^^^^^^^^^^^^^
    AssertionError: exit 70, stderr='fxrates: quote lookup is not implemented yet (task T004)\n'

## Post-build programmatic acceptance
- PASS: 2922b9df-6193-562c-96c3-98b89574e352 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-003 and scenario s1: `quote 2025-01-03 USD` on a file with `2025-01-03,USD,1.0299` prints exactly `2025-01-03 USD 1.0299\n` with exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 3bc57a7b-6132-5c77-b764-4d4a36270f7b (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-003 and scenario s2: the rate `162.40` is printed as written, keeping the trailing zero.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1cc93fa5-c011-568e-a3dd-33f2354c24b6 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and scenario s3: a currency with a row, but no row on the requested date, exits 4 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 57336c1c-ee57-515e-9a82-dfe62cddcb6c (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and scenario s4: a currency with no rows in the file exits 5 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f83d8bdc-ecdd-5713-9605-55fbaca08f75 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004: unknown currencies are reported before missing dates. Here GBP has no rows and the date 2025-01-04 is also absent, so the exit must be 5, not 4.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8a76cbdd-f0ca-5185-8af7-c0f2a226b4f0 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-004 and the edge case "No partial output is written when any requested quote fails": when the first currency resolves and the second fails with exit 4, nothing is written to stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ab6386fd-f97f-519c-ac35-543dc88bbfb6 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-005 and FR-001: an invalid calendar date (`2025-02-30`) is a usage error. Exit must be 2 with empty stdout and a non-empty stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 28cd1e5d-c152-52c1-9d3e-5d4a96c2acc8 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-001: CUR must be three uppercase ASCII letters. Lowercase `usd` is an invalid CUR, so exit must be 2 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 555fc2ab-116b-5c2b-95b7-14229a47eb8e (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-005: a missing FILE exits 1 with empty stdout and a diagnostic on stderr. Distinct from exit 2, which the runtime also produces for a missing script, so the entry-file existence assertion comes first.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 4398c237-865e-55ec-8d33-dd44ec499a85 (speckit/001-dated-quotes-us1.md)
  intent: Measures FR-002 and SC-002: a file with rows in any order must resolve each lookup identically, and repeating the command yields identical output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The block-1 foundation is in place. `quote` is a stub that exits 70, so T004 means replacing that stub with the real lookup. I'll make the edits to `fxrates.py` now.Now the T005 test file. It covers the declared scenarios plus the boundaries the build instructions require: unknown-before-missing ordering, no partial output, row order, and repeat runs.Next I'll run the full project suite (the declared `pytest -q`) and the scenario checks from the spec's acceptance blocks.All 85 tests pass, including the 41 foundation tests from block-1. Next I'll run each declared acceptance assertion (s1–s4, d1–d6) exactly as written, from the application directory. The runner script goes in `/tmp`, outside the build tree.The `quote` command is implemented and all checks pass, including the 10 declared acceptance assertions run as written.

Changes in `fxrates.py`:
- `quote_lines` checks every requested currency for existence first (exit 5), then for a row on the date (exit 4), and returns lines only when all of them resolve.
- `main` now calls `quote_lines` and writes the output. It replaces the old "not implemented" stub and drops the unused `EXIT_NOT_IMPLEMENTED` constant.

New `tests/test_quote.py` (T005) covers exact output, the exit 4 and exit 5 paths, unknown-currency precedence over missing-date, no partial output, file-order independence, repeat-run identity, and the error exit codes that still apply to `quote`.

Verification, run from the application directory:
- `.venv/bin/python -m pytest -q`: 85 passed (41 foundation tests from block-1, 44 new in `tests/test_quote.py`).
- The 10 declared acceptance checks (s1–s4, d1–d6) from `001-dated-quotes-us1.md` were extracted and run unchanged in a separate process: 10 passed, 0 failed.

Notes:
- `COMPASS.md` is listed as missing, so I could not check the write-authorization and protected-path rules. I only touched the two files this step names.
- Output is written as bytes so line endings stay LF on Windows (FR-003).
- The lookup accepts several currencies because the parser already allows that. User Story 2 tests are not written here, as they are out of scope.
- I did not run `git add` or `git commit`.

RESULT: SUCCESS

FILES CHANGED:
- fxrates.py
- tests/test_quote.py

SUMMARY:
Implemented User Story 1 `quote DATE CUR` (T004) in `fxrates.py`: the lookup returns exact `DATE CUR RATE\n` lines with the rate text as written in the file. Unknown currencies exit 5 and missing dates exit 4, with unknown currencies checked first; failures write nothing to stdout. Added `tests/test_quote.py` (T005). Verified with `.venv/bin/python -m pytest -q` (85 passed) and the 10 declared acceptance checks (10 passed).

<blueprint-decisions>
[{"spec":"001-dated-quotes-us1.md","severity":"Low","subject":"Stdout line endings","decision":"Quote output is written through sys.stdout.buffer as UTF-8 bytes so every line ends in LF on Windows as well as Linux and macOS, matching FR-003. The alternative, print(), would emit CRLF on Windows. Is that acceptable?"}]
</blueprint-decisions>
