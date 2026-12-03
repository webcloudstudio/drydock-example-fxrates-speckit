# Feature Specification: Rate History

**Feature Branch**: `002-rate-history`  
**Created**: 2026-12-02  
**Status**: Draft  
**Input**: User description: "List one currency's rates over an inclusive date range from the same local rate file."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - List a currency's rates over a date range (Priority: P1)

An analyst lists every rate of one currency between two dates, inclusive, oldest first.

**Why this priority**: History is the only new capability in this feature.

**Independent Test**: Can be fully tested by running `history` against a small unordered rate file.

**Acceptance Scenarios**:

1. **Given** USD rows dated 2025-01-02, 2025-01-03 and 2025-01-06, **When** the user runs `python fxrates.py --data rates.csv history USD 2025-01-02 2025-01-06`, **Then** standard output is exactly `2025-01-02 1.0321`, `2025-01-03 1.0299` and `2025-01-06 1.0426`, each followed by a newline, and the exit code is 0.
2. **Given** a USD row dated 2025-01-07, **When** the user runs `history USD 2025-01-07 2025-01-07`, **Then** standard output is exactly the one line for that date.
3. **Given** no USD rows between 2025-01-04 and 2025-01-05, **When** the user runs `history USD 2025-01-04 2025-01-05`, **Then** standard output is empty and the exit code is 0.
4. **Given** a USD row dated 2025-01-10 and no JPY row on that date, **When** the user runs `history JPY 2025-01-08 2025-01-10`, **Then** only JPY rows are printed.

---

### Edge Cases

- Rows in the data file may appear in any order; output is always in ascending date order.
- FROM later than TO is a usage error.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The CLI form is `python fxrates.py --data FILE history CUR FROM TO`. CUR, FROM and TO follow the `001-dated-quotes` DATE and CUR rules.
- **FR-002**: The CLI writes one line per row of currency CUR whose date is on or after FROM and on or before TO: the date, one space, the rate text exactly as written, then LF. Lines are in ascending date order.
- **FR-003**: A range with no rows for CUR writes nothing and exits 0. A currency with no rows in FILE exits 5 with empty standard output. FROM later than TO exits 2 with empty standard output.
- **FR-004**: File errors and usage errors follow `001-dated-quotes` FR-005. The `quote` command is unchanged.

### Key Entities

- **Rate**: as defined by `001-dated-quotes`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A history line never contains a rate of another currency.
