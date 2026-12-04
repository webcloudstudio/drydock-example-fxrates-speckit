# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 6833
- execution id: 20261204.033848.927Z-888d7853

## Stories built
- 001-dated-quotes polish (001-dated-quotes-polish) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-polish.md (SP 1917)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Build directory changes
- README.md

## Pre-build acceptance observation
- RED: 82df4d02-92f3-5f2f-9699-bc174273a1f8 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 and T008: `README.md` documents the CLI form, the DATE format and the CUR rule.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "82df4d02-92f3-5f2f-9699-bc174273a1f8.py", line 3, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- RED: 146669a3-5838-5273-980d-d3f64125bb4d (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-002 and T008: `README.md` documents the required header and the UTF-8 encoding of the data file.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "146669a3-5838-5273-980d-d3f64125bb4d.py", line 3, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- RED: c66bab79-8d44-5fb8-aa42-1bb6f7041963 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-004 and FR-005 and T008: `README.md` documents exit codes 1 through 5, each on a line that states its meaning.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c66bab79-8d44-5fb8-aa42-1bb6f7041963.py", line 3, in <module>
        assert os.path.isfile("README.md"), "README.md is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: README.md is missing
- GREEN (prepassed): 6304d572-ed44-555b-9c8b-fb15de9233cc (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 (CUR is three uppercase ASCII letters): the listed member `USD` is accepted and produces a quote line with exit 0.
  return code: 0
- GREEN (prepassed): 3f8075d1-96d8-50f0-981d-8c4a78325793 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 and FR-005 (CUR is three uppercase ASCII letters): lowercase, non-ASCII uppercase and four-letter values are not members and fail with exit 2, empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): a4d4869a-4b95-5e45-86f9-d20f914b1f0f (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-003 and SC-001: a rate written as `162.40` is printed as `162.40`, keeping the trailing zero exactly as written in the file.
  return code: 0

## Post-build programmatic acceptance
- PASS: 82df4d02-92f3-5f2f-9699-bc174273a1f8 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 and T008: `README.md` documents the CLI form, the DATE format and the CUR rule.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 146669a3-5838-5273-980d-d3f64125bb4d (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-002 and T008: `README.md` documents the required header and the UTF-8 encoding of the data file.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c66bab79-8d44-5fb8-aa42-1bb6f7041963 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-004 and FR-005 and T008: `README.md` documents exit codes 1 through 5, each on a line that states its meaning.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6304d572-ed44-555b-9c8b-fb15de9233cc (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 (CUR is three uppercase ASCII letters): the listed member `USD` is accepted and produces a quote line with exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 3f8075d1-96d8-50f0-981d-8c4a78325793 (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-001 and FR-005 (CUR is three uppercase ASCII letters): lowercase, non-ASCII uppercase and four-letter values are not members and fail with exit 2, empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a4d4869a-4b95-5e45-86f9-d20f914b1f0f (speckit/001-dated-quotes-polish.md)
  intent: Intent: Measures FR-003 and SC-001: a rate written as `162.40` is printed as `162.40`, keeping the trailing zero exactly as written in the file.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The build directory has no `README.md`, and the code already implements the CLI. `COMPASS.md` is missing, so I'll limit the change to the `README.md` that T008 requires. Writing it now.The README is written and the existing suite passes. I'll also run the four programmatic acceptance checks for this step against the real CLI, since they exercise the existing code.RESULT: SUCCESS

FILES CHANGED:
- README.md

SUMMARY:
Implemented T008 by writing `README.md` in the build directory. It documents the CLI form `python fxrates.py --data FILE quote DATE CUR [CUR ...]`, the `YYYY-MM-DD` DATE format, the CUR rule (three uppercase ASCII letters), the UTF-8 header `date,currency,rate` and the exit codes 1–5, each on its own line with its meaning. The existing application code was already correct, so no source files changed.

Checks run:
- `.venv/bin/python -m pytest -q`: 85 passed, exit 0.
- Acceptance-equivalent README scan (CLI form, YYYY-MM-DD, uppercase/ASCII, header, UTF-8, exit codes 1–5 each on a line with its keyword): all pass.
- Acceptance-equivalent CLI checks for `001-dated-quotes-polish-cur-listed-form-accepted`, `...cur-outside-set-rejected` (`usd`, `ÜSD`, `USDX` all exit 2 with empty stdout and stderr diagnostic) and `...rate-text-trailing-zeros` (`162.40` printed as written): all pass. I ran these as equivalent scripts, not through the Drydock harness.

Choices I made:
- `COMPASS.md` was missing, so I could not read its write-authorization list. I limited the change to `README.md`, the one file T008 names. Please confirm this is allowed.
- `git status` shows `README.md` as untracked. I did not stage or commit it.

BLOCKERS:
- `COMPASS.md` is missing from the stacked context, so write authorization is unverified. The build proceeded on the assumption that writing `README.md` is in scope.
