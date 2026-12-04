# MANIFEST: FxRates_speckit
updated:     2026-12-04T13:47:18+00:00
state:       approved
blocks:      4
source:      speckit

applied_specs: |
  speckit/001-dated-quotes-foundation.md sha256=adae81ef8c0a85a5f9b90f117a07eef1e172166c06de6abc2cedd315bca92c30 commit=abbdeb3b1c4712796128b86c8a1dc442bfeda912 applied_by=block-1 applied_at=2026-12-04T13:52:05+00:00 build_sha256=39e29747ea62095a1a4a0c53f5eed42539d2b423ad5d6892d7d769135a979a0d
  speckit/001-dated-quotes-polish.md sha256=b96aeaaa573a69f04e5e55c04ed98804b8ad890716354d723265472ca7ac10f8 commit=abbdeb3b1c4712796128b86c8a1dc442bfeda912 applied_by=block-4 applied_at=2026-12-04T13:53:15+00:00 build_sha256=88a60f2e06152677e78209effaccefcb8cf586a88a662ffd8051da67f1a09b46
  speckit/001-dated-quotes-us1.md sha256=8982e8e1b255e4a3d7c678dc85111ebaec79b83393aa2b2c84ad56474c5aa44a commit=abbdeb3b1c4712796128b86c8a1dc442bfeda912 applied_by=block-2 applied_at=2026-12-04T13:52:29+00:00 build_sha256=108865c2ff394a85bacd7079fb660f9e349588d86fc5f5ba009db9235df8e43b
  speckit/001-dated-quotes-us2.md sha256=2dec03f98288bf7c4052ebabfd5edc1592b9a6fd09ac39c7c4f4e02d3d2b6f94 commit=abbdeb3b1c4712796128b86c8a1dc442bfeda912 applied_by=block-3 applied_at=2026-12-04T13:52:40+00:00 build_sha256=f3f670fb7d0d0c5936f6541a6642c68a477dfe271e1c80f11b1a937c376de6c3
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
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-4.md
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
state: closed/implemented
