# Implementation Plan: Dated Currency Quotes

**Branch**: `001-dated-quotes` | **Date**: 2026-12-02 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-dated-quotes/spec.md`

## Summary

A Python command-line tool that quotes euro exchange rates by date from a local CSV file. One
shared reader loads and validates the file; the `quote` subcommand formats exact rate text.

## Technical Context

**Language/Version**: Python 3.11  
**Primary Dependencies**: Python standard library only (`argparse`, `csv`, `datetime`)  
**Storage**: N/A (read-only local CSV file named by `--data`)  
**Testing**: pytest  
**Target Platform**: Linux, macOS and Windows command line
**Project Type**: single  
**Performance Goals**: A 10,000-row file is answered in under one second  
**Constraints**: Offline; rate text is never reformatted  
**Scale/Scope**: One data file, any number of currencies

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Command-line interface with stdout results and stderr diagnostics: pass.
- Local data only: pass, the file path is an argument.
- Exact output: pass, rate fields are kept as text.

## Project Structure

### Documentation (this feature)

```text
specs/001-dated-quotes/
├── plan.md
├── spec.md
└── tasks.md
```

### Source Code (repository root)

```text
fxrates.py            # CLI entry point and subcommand dispatch
fxrates_data.py       # shared rate-file reader and validation
tests/
└── test_quote.py
```

**Structure Decision**: Single project. `fxrates_data.py` owns reading the rate file so later
features reuse it.
