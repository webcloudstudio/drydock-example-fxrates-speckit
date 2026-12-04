# Feature Specification: Dated Currency Quotes

**Feature Branch**: `001-dated-quotes`  
**Created**: 2026-12-02  
**Status**: Draft  
**Input**: User description: "Quote euro exchange rates for one or more currencies on a date from a local CSV file."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Quote one currency on a date (Priority: P1)

An analyst looks up the euro rate of one currency on one date from a local rate file.

**Why this priority**: Every other use of the rate file needs a single dated lookup.

**Independent Test**: Can be fully tested by running `quote` against a small rate file and comparing the exact output line.

**Acceptance Scenarios**:

1. **Given** a rate file with the row `2025-01-03,USD,1.0299`, **When** the user runs `python fxrates.py --data rates.csv quote 2025-01-03 USD`, **Then** standard output is exactly `2025-01-03 USD 1.0299` followed by a newline and the exit code is 0.
2. **Given** a rate file with the row `2025-01-03,JPY,162.40`, **When** the user quotes JPY on 2025-01-03, **Then** the rate is printed as `162.40`, exactly as written.
3. **Given** a rate file with no rows dated 2025-01-04, **When** the user quotes USD on 2025-01-04, **Then** the exit code is 4 and standard output is empty.
4. **Given** a rate file with no rows for GBP, **When** the user quotes GBP on any date, **Then** the exit code is 5 and standard output is empty.

---

### User Story 2 - Quote several currencies on one date (Priority: P2)

An analyst quotes two or more currencies on the same date in one command.

**Why this priority**: Comparing currencies on a date is the most common follow-up to a single quote.

**Independent Test**: Can be fully tested by quoting USD and JPY together and checking the order of the output lines.

**Acceptance Scenarios**:

1. **Given** rows for USD and JPY dated 2025-01-06, **When** the user runs `python fxrates.py --data rates.csv quote 2025-01-06 JPY USD`, **Then** standard output is the JPY line followed by the USD line and the exit code is 0.
2. **Given** a USD row dated 2025-01-10 and no JPY row on that date, **When** the user quotes USD and JPY on 2025-01-10, **Then** the exit code is 4 and standard output is empty.

---

### Edge Cases

- Rows in the data file may appear in any order.
- A known currency with no row on a date that has other rows exits 4.
- No partial output is written when any requested quote fails.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The CLI form is `python fxrates.py --data FILE quote DATE CUR [CUR ...]`. DATE is `YYYY-MM-DD` and a valid calendar date. CUR is three uppercase ASCII letters.
- **FR-002**: FILE is UTF-8 CSV with the header `date,currency,rate`. Each row holds an ISO date, a currency code and a rate in units of currency per one euro. Rows may appear in any order. A date and currency pair appears at most once.
- **FR-003**: For each CUR, in argument order, the CLI writes `DATE CUR RATE` separated by single spaces and followed by LF. RATE is the rate field exactly as written in FILE.
- **FR-004**: A currency with no rows in FILE exits 5. A requested currency with no row on DATE exits 4. Unknown currencies are reported before missing dates. Either failure writes nothing to standard output.
- **FR-005**: A missing or unreadable FILE exits 1. A malformed FILE exits 3. A usage error, including a missing subcommand, a missing `--data`, an invalid DATE or an invalid CUR, exits 2. Every failure writes empty standard output and a diagnostic to standard error.

### Key Entities

- **Rate**: a date, a currency code and the rate text for that pair.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every quote equals the rate text in the data file byte for byte.
- **SC-002**: Repeating a command over an unchanged file produces identical output.
