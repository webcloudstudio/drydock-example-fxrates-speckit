---
drydock_blueprint_id: c40e3046-0603-40f6-83a0-4b83195078fe
drydock_core_id: c40e3046-0603-40f6-83a0-4b83195078fe
---
<!-- Spec Kit work source: a42dd7849202e0f11dd6c7bb6cd2a24223b5618f55b2efbca6eb1da6ce319725 -->
# ACCEPTANCE: 001-dated-quotes US2: Quote several currencies on one date

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-dated-quotes-us2` |
| Kind | story |
| Feature | `001-dated-quotes` |
| Source tasks | `T006`, `T007` |

## Sources

- `specs/001-dated-quotes/spec.md` sha256 `049a34c865543617`
- `specs/001-dated-quotes/plan.md` sha256 `235c9232b7a12efa`
- `specs/001-dated-quotes/tasks.md` sha256 `1cba6cfc9ad3f390`
- `.specify/memory/constitution.md` sha256 `7453dfb342d7ced6`

## Source Scenarios

- `001-dated-quotes-us2-s1` — **Given** rows for USD and JPY dated 2025-01-06, **When** the user runs `python fxrates.py --data rates.csv quote 2025-01-06 JPY USD`, **Then** standard output is the JPY line followed by the USD line and the exit code is 0.
- `001-dated-quotes-us2-s2` — **Given** a USD row dated 2025-01-10 and no JPY row on that date, **When** the user quotes USD and JPY on 2025-01-10, **Then** the exit code is 4 and standard output is empty.

## Programmatic Acceptance

### 001-dated-quotes-us2-s1
Measures scenario s1 and FR-002, FR-003: two currencies on one date print in argument order, with the file's rows in USD-then-JPY order and the rate text kept exactly as written.

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-06,USD,1.0299\n")
        f.write("2025-01-06,JPY,162.40\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-06", "JPY", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, (r.returncode, r.stderr)
    assert r.stdout == "2025-01-06 JPY 162.40\n2025-01-06 USD 1.0299\n", repr(r.stdout)
```

### 001-dated-quotes-us2-s2
Measures scenario s2 and FR-004: a requested currency with no row on DATE exits 4 with empty standard output. A JPY row on another date is included so JPY is a known currency; without it the case would exit 5 instead.

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-09,JPY,161.90\n")
        f.write("2025-01-10,USD,1.0301\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-10", "USD", "JPY"],
        capture_output=True, text=True,
    )
    assert r.returncode == 4, (r.returncode, r.stderr)
    assert r.stdout == "", repr(r.stdout)
```

### 001-dated-quotes-us2-partial-exit5
Measures FR-003 and FR-004: when a later argument is a currency with no rows in FILE, the command exits 5 and writes nothing, not even the earlier valid USD line, and reports a diagnostic on standard error (FR-005).

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-06,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-06", "USD", "GBP"],
        capture_output=True, text=True,
    )
    assert r.returncode == 5, (r.returncode, r.stderr)
    assert r.stdout == "", repr(r.stdout)
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-us2-unknown-before-missing
Measures FR-004: with USD known but missing on 2025-01-10 and GBP absent from FILE, the unknown currency is reported first, so the command exits 5 rather than 4 and writes nothing to standard output.

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-06,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-10", "USD", "GBP"],
        capture_output=True, text=True,
    )
    assert r.returncode == 5, (r.returncode, r.stderr)
    assert r.stdout == "", repr(r.stdout)
```

### 001-dated-quotes-us2-cur-accept
Measures FR-001: a single three-letter uppercase ASCII currency code is accepted as a CUR member and prints its rate line with exit 0.

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-06,JPY,162.40\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-06", "JPY"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, (r.returncode, r.stderr)
    assert r.stdout == "2025-01-06 JPY 162.40\n", repr(r.stdout)
```

### 001-dated-quotes-us2-cur-reject
Measures FR-001 and FR-005: CUR values outside the set of three uppercase ASCII letters (lowercase, too long, too short, digit, and a non-ASCII uppercase letter) are rejected as usage errors with exit 2, empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = "fxrates.py"
assert os.path.isfile(entry)

bad_codes = ["usd", "USDX", "US", "U5D", "\u00dcSD"]

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n")
        f.write("2025-01-06,USD,1.0299\n")
    for code in bad_codes:
        r = subprocess.run(
            [sys.executable, entry, "--data", data, "quote", "2025-01-06", code],
            capture_output=True, text=True,
        )
        assert r.returncode == 2, (code, r.returncode, r.stderr)
        assert r.stdout == "", (code, repr(r.stdout))
        assert r.stderr.strip() != "", (code, "no diagnostic on stderr")
```
