---
description: "Task list for Dated Currency Quotes"
---

# Tasks: Dated Currency Quotes

**Input**: Design documents from `/specs/001-dated-quotes/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Create `fxrates.py` with an `argparse` entry point taking `--data FILE` and subcommands

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T002 Implement the rate-file reader in `fxrates_data.py`: header check, row validation, exit 1 and exit 3 failures (depends on T001)
- [ ] T003 [P] Implement DATE and CUR argument validation with exit 2 in `fxrates.py` (depends on T001)

**Checkpoint**: Foundation ready - user story implementation can now begin

## Phase 3: User Story 1 - Quote one currency on a date (Priority: P1) 🎯 MVP

**Goal**: `quote DATE CUR` prints the exact rate line.

**Independent Test**: Quote USD on 2025-01-03 from a small file.

- [ ] T004 [US1] Implement `quote` for one currency with exit 4 and exit 5 in `fxrates.py` (depends on T002, T003)
- [ ] T005 [P] [US1] Add tests for exact output, missing date and unknown currency in `tests/test_quote.py`

## Phase 4: User Story 2 - Quote several currencies on one date (Priority: P2)

**Goal**: `quote DATE CUR CUR ...` prints one line per currency in argument order, all or nothing.

**Independent Test**: Quote JPY and USD on 2025-01-06 and check line order.

- [ ] T006 [US2] Extend `quote` to several currencies with no partial output in `fxrates.py` (depends on T004)
- [ ] T007 [P] [US2] Add tests for argument order and a missing pair in `tests/test_quote.py`

## Phase 5: Polish & Cross-Cutting Concerns

- [ ] T008 [P] Document the CLI and data format in `README.md`

## Dependencies & Execution Order

- Setup (Phase 1) has no dependencies.
- Foundational (Phase 2) blocks every user story.
- User Story 2 extends the User Story 1 `quote` command.
- Polish follows the user stories.
