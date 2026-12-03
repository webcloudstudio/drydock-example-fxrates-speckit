# Implementation Plan: Rate History

**Branch**: `002-rate-history` | **Date**: 2026-12-02 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-rate-history/spec.md`

## Summary

Add a `history` subcommand that reuses the shared rate-file reader. This feature depends on
001-dated-quotes for the reader and argument validation.

## Technical Context

**Language/Version**: Python 3.11  
**Primary Dependencies**: Python standard library only  
**Storage**: N/A (read-only local CSV file named by `--data`)  
**Testing**: pytest  
**Target Platform**: Linux, macOS and Windows command line
**Project Type**: single

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Shares the 001-dated-quotes reader as the constitution requires: pass.

## Project Structure

### Source Code (repository root)

```text
fxrates.py            # adds the history subcommand
fxrates_data.py       # unchanged shared reader
tests/
└── test_history.py
```

**Structure Decision**: Single project, unchanged from 001-dated-quotes.
