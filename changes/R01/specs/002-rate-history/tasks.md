---
description: "Task list for Rate History"
---

# Tasks: Rate History

**Input**: Design documents from `/specs/002-rate-history/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

## Format: `[ID] [P?] [Story] Description`

## Phase 1: User Story 1 - List a currency's rates over a date range (Priority: P1) 🎯 MVP

**Goal**: `history CUR FROM TO` prints inclusive, ascending, single-currency rate lines.

- [ ] T001 [US1] Implement `history` in `fxrates.py` using the `fxrates_data.py` reader
- [ ] T002 [US1] Reject FROM later than TO with exit 2 (depends on T001)
- [ ] T003 [P] [US1] Add tests for inclusive endpoints, ordering, one-day and empty ranges and currency isolation in `tests/test_history.py` (depends on T001)

## Dependencies & Execution Order

- This feature requires 001-dated-quotes to be complete.
