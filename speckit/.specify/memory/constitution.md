# FxRates Constitution

## Core Principles

### I. Command-Line Interface
The application is a single Python 3.11 command-line program using only the standard library. Text in/out protocol: arguments → stdout, errors → stderr.

### II. Local Data Only
Rates come only from the local CSV file named on the command line. The application never downloads data.

### III. Exact Output
Rates are printed exactly as written in the data file. Output formats, ordering and exit codes are part of the contract.

## Additional Constraints

Every feature shares one data-file reader. A feature that reads rate data depends on the feature that owns the reader.

## Governance

This constitution supersedes other practices. Amendments are recorded with a version change.

**Version**: 1.0.0 | **Ratified**: 2026-12-02 | **Last Amended**: 2026-12-02
