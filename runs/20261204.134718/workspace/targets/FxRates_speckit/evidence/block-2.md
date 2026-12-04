# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 10296
- execution id: -

## Stories built
- 001-dated-quotes US1: Quote one currency on a date (001-dated-quotes-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-us1.md (SP 5304)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Pre-build acceptance observation
- GREEN (prepassed): ba9f89c4-9847-51c5-a8f3-395098eb8c88 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s1` (FR-001, FR-003): a USD quote on 2025-01-03 prints the exact line and exits 0.
  return code: 0
- GREEN (prepassed): cb187d28-5f74-5823-ae83-a9cf51b343b4 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s2` (FR-003, SC-001): the JPY rate is printed exactly as written, `162.40` with its trailing zero.
  return code: 0
- GREEN (prepassed): f5b558b0-e48d-5573-82d3-7b6136320359 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s3` (FR-004, FR-005): a missing date exits 4 with empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): 4e92589e-6e5e-5f8d-b9b9-47ddfc7d5eab (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s4` (FR-004, FR-005): a currency with no rows exits 5 with empty stdout and a stderr diagnostic, on any date.
  return code: 0
- GREEN (prepassed): d3e719f3-e1e7-51f0-ae20-1004c202fdc8 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures SC-001 and FR-003 at a boundary the scenarios miss: a rate with a trailing zero, `1.10`, is never reformatted to `1.1`.
  return code: 0
- GREEN (prepassed): 0f20d25f-972f-5cd7-82bb-ce6f2f0239c0 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-002 (rows may appear in any order): the matching row is found when it is the last line of the file.
  return code: 0
- GREEN (prepassed): 7886fc8f-7b6e-5f39-9df2-d55e5f3a3b37 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-004 (unknown currencies are reported before missing dates): GBP is absent and 2025-01-04 is also absent, so the exit code must be 5, not 4.
  return code: 0
- GREEN (prepassed): bb8a61e7-152b-5d51-9c00-2012b15195b8 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-001 (DATE is `YYYY-MM-DD` and a valid calendar date): a leap day is accepted, while an impossible date, an unpadded date and a two-digit year are rejected as usage errors.
  return code: 0
- GREEN (prepassed): ba12420b-6ffe-56e7-94a4-db7ce60138f6 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-001 (CUR is three uppercase ASCII letters): `USD` is accepted, while lowercase, short, long, digit-bearing and non-ASCII uppercase codes are rejected as usage errors.
  return code: 0
- GREEN (prepassed): 029494be-9d4c-525b-a1fc-2daca30b717a (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (usage errors exit 2): a missing `--data` and a missing subcommand each exit 2 with empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): 3d15007c-4316-51b9-93df-62478036f288 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (a missing FILE exits 1): the named rate file does not exist, so the run exits 1 with empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): dd590a0c-2521-5f11-9038-e3572cdedac5 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (a malformed FILE exits 3): a file whose header is not `date,currency,rate` exits 3 with empty stdout and a stderr diagnostic.
  return code: 0
- GREEN (prepassed): 06adb528-cf0b-54c4-9761-7c855264b409 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures SC-002 (repeating a command over an unchanged file gives identical output): two runs return the correct line and the same exit code.
  return code: 0

## Post-build programmatic acceptance
- PASS: ba9f89c4-9847-51c5-a8f3-395098eb8c88 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s1` (FR-001, FR-003): a USD quote on 2025-01-03 prints the exact line and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: cb187d28-5f74-5823-ae83-a9cf51b343b4 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s2` (FR-003, SC-001): the JPY rate is printed exactly as written, `162.40` with its trailing zero.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: f5b558b0-e48d-5573-82d3-7b6136320359 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s3` (FR-004, FR-005): a missing date exits 4 with empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 4e92589e-6e5e-5f8d-b9b9-47ddfc7d5eab (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures scenario `001-dated-quotes-us1-s4` (FR-004, FR-005): a currency with no rows exits 5 with empty stdout and a stderr diagnostic, on any date.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: d3e719f3-e1e7-51f0-ae20-1004c202fdc8 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures SC-001 and FR-003 at a boundary the scenarios miss: a rate with a trailing zero, `1.10`, is never reformatted to `1.1`.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 0f20d25f-972f-5cd7-82bb-ce6f2f0239c0 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-002 (rows may appear in any order): the matching row is found when it is the last line of the file.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 7886fc8f-7b6e-5f39-9df2-d55e5f3a3b37 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-004 (unknown currencies are reported before missing dates): GBP is absent and 2025-01-04 is also absent, so the exit code must be 5, not 4.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: bb8a61e7-152b-5d51-9c00-2012b15195b8 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-001 (DATE is `YYYY-MM-DD` and a valid calendar date): a leap day is accepted, while an impossible date, an unpadded date and a two-digit year are rejected as usage errors.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: ba12420b-6ffe-56e7-94a4-db7ce60138f6 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-001 (CUR is three uppercase ASCII letters): `USD` is accepted, while lowercase, short, long, digit-bearing and non-ASCII uppercase codes are rejected as usage errors.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 029494be-9d4c-525b-a1fc-2daca30b717a (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (usage errors exit 2): a missing `--data` and a missing subcommand each exit 2 with empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 3d15007c-4316-51b9-93df-62478036f288 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (a missing FILE exits 1): the named rate file does not exist, so the run exits 1 with empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: dd590a0c-2521-5f11-9038-e3572cdedac5 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures FR-005 (a malformed FILE exits 3): a file whose header is not `date,currency,rate` exits 3 with empty stdout and a stderr diagnostic.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 06adb528-cf0b-54c4-9761-7c855264b409 (speckit/001-dated-quotes-us1.md)
  intent: Intent: Measures SC-002 (repeating a command over an unchanged file gives identical output): two runs return the correct line and the same exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
