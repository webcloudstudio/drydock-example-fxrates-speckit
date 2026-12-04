# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 7572
- execution id: -

## Stories built
- 001-dated-quotes US2: Quote several currencies on one date (001-dated-quotes-us2) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-us2.md (SP 2584)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Pre-build acceptance observation
- GREEN (prepassed): d938d1da-5dc7-51f4-a7ca-3abc732e2fd7 (speckit/001-dated-quotes-us2.md)
  intent: Measures scenario s1 and FR-002, FR-003: two currencies on one date print in argument order, with the file's rows in USD-then-JPY order and the rate text kept exactly as written.
  return code: 0
- GREEN (prepassed): f5e5863f-7509-57b2-b914-45a9956f691e (speckit/001-dated-quotes-us2.md)
  intent: Measures scenario s2 and FR-004: a requested currency with no row on DATE exits 4 with empty standard output. A JPY row on another date is included so JPY is a known currency; without it the case would exit 5 instead.
  return code: 0
- GREEN (prepassed): f0749677-a991-5bdf-802f-0b039e8ce6b4 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-003 and FR-004: when a later argument is a currency with no rows in FILE, the command exits 5 and writes nothing, not even the earlier valid USD line, and reports a diagnostic on standard error (FR-005).
  return code: 0
- GREEN (prepassed): 4439ca28-ab62-5b6e-a449-a91d2a7dc31d (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-004: with USD known but missing on 2025-01-10 and GBP absent from FILE, the unknown currency is reported first, so the command exits 5 rather than 4 and writes nothing to standard output.
  return code: 0
- GREEN (prepassed): a024ab56-0953-5af1-9f1b-ab0707324d70 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-001: a single three-letter uppercase ASCII currency code is accepted as a CUR member and prints its rate line with exit 0.
  return code: 0
- GREEN (prepassed): 1373d23a-2a2b-5696-832d-15a396fa1078 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-001 and FR-005: CUR values outside the set of three uppercase ASCII letters (lowercase, too long, too short, digit, and a non-ASCII uppercase letter) are rejected as usage errors with exit 2, empty standard output and a diagnostic on standard error.
  return code: 0

## Post-build programmatic acceptance
- PASS: d938d1da-5dc7-51f4-a7ca-3abc732e2fd7 (speckit/001-dated-quotes-us2.md)
  intent: Measures scenario s1 and FR-002, FR-003: two currencies on one date print in argument order, with the file's rows in USD-then-JPY order and the rate text kept exactly as written.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: f5e5863f-7509-57b2-b914-45a9956f691e (speckit/001-dated-quotes-us2.md)
  intent: Measures scenario s2 and FR-004: a requested currency with no row on DATE exits 4 with empty standard output. A JPY row on another date is included so JPY is a known currency; without it the case would exit 5 instead.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: f0749677-a991-5bdf-802f-0b039e8ce6b4 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-003 and FR-004: when a later argument is a currency with no rows in FILE, the command exits 5 and writes nothing, not even the earlier valid USD line, and reports a diagnostic on standard error (FR-005).
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 4439ca28-ab62-5b6e-a449-a91d2a7dc31d (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-004: with USD known but missing on 2025-01-10 and GBP absent from FILE, the unknown currency is reported first, so the command exits 5 rather than 4 and writes nothing to standard output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: a024ab56-0953-5af1-9f1b-ab0707324d70 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-001: a single three-letter uppercase ASCII currency code is accepted as a CUR member and prints its rate line with exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 1373d23a-2a2b-5696-832d-15a396fa1078 (speckit/001-dated-quotes-us2.md)
  intent: Measures FR-001 and FR-005: CUR values outside the set of three uppercase ASCII letters (lowercase, too long, too short, digit, and a non-ASCII uppercase letter) are rejected as usage errors with exit 2, empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.134718/build/.drydock-candidates/72798a4a-ac11-436d-bafd-34fc132f7cc0/c1ff12c0-3496-4e7a-b1bb-b0faefbc4977/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
