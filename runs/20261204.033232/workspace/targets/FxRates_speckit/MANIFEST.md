# MANIFEST: FxRates_speckit
updated:     2026-12-04T03:32:32+00:00
state:       approved
blocks:      4
source:      speckit

applied_specs: |
  speckit/001-dated-quotes-foundation.md sha256=9a38b09e64be9a5861f595c0d20b520377320ed67b708838072684290f4718e6 commit=d224e0d2c778653dc6d6a4e905432992bfdbe8c0 applied_by=block-1 applied_at=2026-12-04T03:37:12+00:00 build_sha256=42d405bccb78c92d79a937cb06e39481010f0afd64a8bff63962bb7edb2e2cf7
  speckit/001-dated-quotes-us1.md sha256=2c75e3e3ba0785471970923d6e0b0506005b02403f61b32d653ffaecb743f36b commit=d224e0d2c778653dc6d6a4e905432992bfdbe8c0 applied_by=block-2 applied_at=2026-12-04T03:38:31+00:00 build_sha256=f14bf8bdef830f658172f21ebf45d90fca65bac6adc52a5f385c08788bf486ff
  speckit/001-dated-quotes-us2.md sha256=12ab0ef9ca0e379d00d70bb991f277d166a2a4f1a38a9c92fdc0b18d370cbe4d commit=d224e0d2c778653dc6d6a4e905432992bfdbe8c0 applied_by=block-3 applied_at=2026-12-04T03:38:43+00:00 build_sha256=8a17e3cafd01075dab1ee85408e8ad8666988538a21b946d4440707389064e98
## story 1: 001-dated-quotes foundation
id:           001-dated-quotes-foundation
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
type:         foundational
kind:         capability
phase:        1
block:        1
implements:   speckit/001-dated-quotes-foundation.md
context:      specs/001-dated-quotes/spec.md, specs/001-dated-quotes/plan.md, specs/001-dated-quotes/tasks.md, .specify/memory/constitution.md
instructions: |
  Implement 001-dated-quotes foundation from the Spec Kit sources for 001-dated-quotes in context. They are authoritative; do not edit them.
  Source tasks (completion boxes are not evidence):
  - T001: Create `fxrates.py` with an `argparse` entry point taking `--data FILE` and subcommands
  - T002: Implement the rate-file reader in `fxrates_data.py`: header check, row validation, exit 1 and exit 3 failures (depends on T001)
  - T003: Implement DATE and CUR argument validation with exit 2 in `fxrates.py` (depends on T001)
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   builder
acceptance:   yes
state: closed/implemented

## story 2: 001-dated-quotes US1: Quote one currency on a date
id:           001-dated-quotes-us1
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
type:         service
kind:         capability
phase:        2
block:        2
implements:   speckit/001-dated-quotes-us1.md
context:      specs/001-dated-quotes/spec.md, specs/001-dated-quotes/plan.md, specs/001-dated-quotes/tasks.md, .specify/memory/constitution.md
instructions: |
  Implement 001-dated-quotes US1: Quote one currency on a date from the Spec Kit sources for 001-dated-quotes in context. They are authoritative; do not edit them.
  Scope: User Story 1 only.
  Source tasks (completion boxes are not evidence):
  - T004: Implement `quote` for one currency with exit 4 and exit 5 in `fxrates.py` (depends on T002, T003)
  - T005: Add tests for exact output, missing date and unknown currency in `tests/test_quote.py`
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   consumer
depends:      001-dated-quotes-foundation
acceptance:   yes
state: closed/implemented

## story 3: 001-dated-quotes US2: Quote several currencies on one date
id:           001-dated-quotes-us2
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
type:         service
kind:         capability
phase:        3
block:        3
implements:   speckit/001-dated-quotes-us2.md
context:      specs/001-dated-quotes/spec.md, specs/001-dated-quotes/plan.md, specs/001-dated-quotes/tasks.md, .specify/memory/constitution.md
instructions: |
  Implement 001-dated-quotes US2: Quote several currencies on one date from the Spec Kit sources for 001-dated-quotes in context. They are authoritative; do not edit them.
  Scope: User Story 2 only.
  Source tasks (completion boxes are not evidence):
  - T006: Extend `quote` to several currencies with no partial output in `fxrates.py` (depends on T004)
  - T007: Add tests for argument order and a missing pair in `tests/test_quote.py`
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   consumer
depends:      001-dated-quotes-foundation, 001-dated-quotes-us1
acceptance:   yes
state: closed/implemented

## story 4: 001-dated-quotes polish
id:           001-dated-quotes-polish
type:         service
kind:         integration
phase:        4
block:        4
implements:   speckit/001-dated-quotes-polish.md
context:      specs/001-dated-quotes/spec.md, specs/001-dated-quotes/plan.md, specs/001-dated-quotes/tasks.md, .specify/memory/constitution.md
instructions: |
  Implement 001-dated-quotes polish from the Spec Kit sources for 001-dated-quotes in context. They are authoritative; do not edit them.
  Source tasks (completion boxes are not evidence):
  - T008: Document the CLI and data format in `README.md`
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   consumer
depends:      001-dated-quotes-us1, 001-dated-quotes-us2
acceptance:   yes
state:        pending
