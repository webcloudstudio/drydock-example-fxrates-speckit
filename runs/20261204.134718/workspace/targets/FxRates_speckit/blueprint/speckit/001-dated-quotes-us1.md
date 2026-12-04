---
drydock_blueprint_id: 33ccd280-1753-4200-9e52-b8a56c1b6ee9
drydock_core_id: 33ccd280-1753-4200-9e52-b8a56c1b6ee9
---
<!-- Spec Kit work source: a42dd7849202e0f11dd6c7bb6cd2a24223b5618f55b2efbca6eb1da6ce319725 -->
# ACCEPTANCE: 001-dated-quotes US1: Quote one currency on a date

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-dated-quotes-us1` |
| Kind | story |
| Feature | `001-dated-quotes` |
| Source tasks | `T004`, `T005` |

## Sources

- `specs/001-dated-quotes/spec.md` sha256 `049a34c865543617`
- `specs/001-dated-quotes/plan.md` sha256 `235c9232b7a12efa`
- `specs/001-dated-quotes/tasks.md` sha256 `1cba6cfc9ad3f390`
- `.specify/memory/constitution.md` sha256 `7453dfb342d7ced6`

## Source Scenarios

- `001-dated-quotes-us1-s1` — **Given** a rate file with the row `2025-01-03,USD,1.0299`, **When** the user runs `python fxrates.py --data rates.csv quote 2025-01-03 USD`, **Then** standard output is exactly `2025-01-03 USD 1.0299` followed by a newline and the exit code is 0.
- `001-dated-quotes-us1-s2` — **Given** a rate file with the row `2025-01-03,JPY,162.40`, **When** the user quotes JPY on 2025-01-03, **Then** the rate is printed as `162.40`, exactly as written.
- `001-dated-quotes-us1-s3` — **Given** a rate file with no rows dated 2025-01-04, **When** the user quotes USD on 2025-01-04, **Then** the exit code is 4 and standard output is empty.
- `001-dated-quotes-us1-s4` — **Given** a rate file with no rows for GBP, **When** the user quotes GBP on any date, **Then** the exit code is 5 and standard output is empty.

## Programmatic Acceptance

### 001-dated-quotes-us1-s1
Intent: Measures scenario `001-dated-quotes-us1-s1` (FR-001, FR-003): a USD quote on 2025-01-03 prints the exact line and exits 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 0, (r.returncode, r.stderr)
assert r.stdout == b"2025-01-03 USD 1.0299\n", r.stdout
```

### 001-dated-quotes-us1-s2
Intent: Measures scenario `001-dated-quotes-us1-s2` (FR-003, SC-001): the JPY rate is printed exactly as written, `162.40` with its trailing zero.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,JPY,162.40\n")
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "JPY"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 0, (r.returncode, r.stderr)
assert r.stdout == b"2025-01-03 JPY 162.40\n", r.stdout
```

### 001-dated-quotes-us1-s3
Intent: Measures scenario `001-dated-quotes-us1-s3` (FR-004, FR-005): a missing date exits 4 with empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, "control quote on a present date must succeed first"
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-04", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 4, r.returncode
assert r.stdout == b"", r.stdout
assert r.stderr.strip(), "no diagnostic on stderr"
```

### 001-dated-quotes-us1-s4
Intent: Measures scenario `001-dated-quotes-us1-s4` (FR-004, FR-005): a currency with no rows exits 5 with empty stdout and a stderr diagnostic, on any date.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, "control quote for USD must succeed first"
    for day in ("2025-01-03", "2026-12-04"):
        r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", day, "GBP"],
                           cwd=tmp, capture_output=True)
        assert r.returncode == 5, (day, r.returncode)
        assert r.stdout == b"", (day, r.stdout)
        assert r.stderr.strip(), (day, "no diagnostic on stderr")
```

### 001-dated-quotes-us1-rate-as-written
Intent: Measures SC-001 and FR-003 at a boundary the scenarios miss: a rate with a trailing zero, `1.10`, is never reformatted to `1.1`.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.10\n")
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 0, (r.returncode, r.stderr)
assert r.stdout == b"2025-01-03 USD 1.10\n", r.stdout
```

### 001-dated-quotes-us1-row-order
Intent: Measures FR-002 (rows may appear in any order): the matching row is found when it is the last line of the file.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-04,JPY,160.10\n2025-01-02,USD,1.0100\n2025-01-03,USD,1.0299\n")
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 0, (r.returncode, r.stderr)
assert r.stdout == b"2025-01-03 USD 1.0299\n", r.stdout
```

### 001-dated-quotes-us1-unknown-before-missing
Intent: Measures FR-004 (unknown currencies are reported before missing dates): GBP is absent and 2025-01-04 is also absent, so the exit code must be 5, not 4.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, "control quote must succeed first"
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-04", "GBP"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 5, r.returncode
assert r.stdout == b"", r.stdout
```

### 001-dated-quotes-us1-date-closed-set
Intent: Measures FR-001 (DATE is `YYYY-MM-DD` and a valid calendar date): a leap day is accepted, while an impossible date, an unpadded date and a two-digit year are rejected as usage errors.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2024-02-29,USD,1.0\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2024-02-29", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, (ok.returncode, ok.stderr)
    assert ok.stdout == b"2024-02-29 USD 1.0\n", ok.stdout
    for bad in ("2025-02-30", "2025-1-3", "25-01-03"):
        r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", bad, "USD"],
                           cwd=tmp, capture_output=True)
        assert r.returncode == 2, (bad, r.returncode)
        assert r.stdout == b"", (bad, r.stdout)
        assert r.stderr.strip(), (bad, "no diagnostic on stderr")
```

### 001-dated-quotes-us1-cur-closed-set
Intent: Measures FR-001 (CUR is three uppercase ASCII letters): `USD` is accepted, while lowercase, short, long, digit-bearing and non-ASCII uppercase codes are rejected as usage errors.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, (ok.returncode, ok.stderr)
    for bad in ("usd", "US", "USDX", "U5D", "\u00dcSD"):
        r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", bad],
                           cwd=tmp, capture_output=True)
        assert r.returncode == 2, (bad, r.returncode)
        assert r.stdout == b"", (bad, r.stdout)
        assert r.stderr.strip(), (bad, "no diagnostic on stderr")
```

### 001-dated-quotes-us1-usage-errors
Intent: Measures FR-005 (usage errors exit 2): a missing `--data` and a missing subcommand each exit 2 with empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    ok = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                        cwd=tmp, capture_output=True)
    assert ok.returncode == 0, "control quote must succeed first"
    cases = {
        "missing --data": [sys.executable, entry, "quote", "2025-01-03", "USD"],
        "missing subcommand": [sys.executable, entry, "--data", "rates.csv"],
    }
    for name, argv in cases.items():
        r = subprocess.run(argv, cwd=tmp, capture_output=True)
        assert r.returncode == 2, (name, r.returncode)
        assert r.stdout == b"", (name, r.stdout)
        assert r.stderr.strip(), (name, "no diagnostic on stderr")
```

### 001-dated-quotes-us1-missing-file
Intent: Measures FR-005 (a missing FILE exits 1): the named rate file does not exist, so the run exits 1 with empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    r = subprocess.run([sys.executable, entry, "--data", "absent.csv", "quote", "2025-01-03", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 1, r.returncode
assert r.stdout == b"", r.stdout
assert r.stderr.strip(), "no diagnostic on stderr"
```

### 001-dated-quotes-us1-malformed-file
Intent: Measures FR-005 (a malformed FILE exits 3): a file whose header is not `date,currency,rate` exits 3 with empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,value\n2025-01-03,USD,1.0299\n")
    r = subprocess.run([sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"],
                       cwd=tmp, capture_output=True)
assert r.returncode == 3, r.returncode
assert r.stdout == b"", r.stdout
assert r.stderr.strip(), "no diagnostic on stderr"
```

### 001-dated-quotes-us1-repeatable
Intent: Measures SC-002 (repeating a command over an unchanged file gives identical output): two runs return the correct line and the same exit code.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py missing"
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "rates.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    argv = [sys.executable, entry, "--data", "rates.csv", "quote", "2025-01-03", "USD"]
    first = subprocess.run(argv, cwd=tmp, capture_output=True)
    second = subprocess.run(argv, cwd=tmp, capture_output=True)
assert first.returncode == 0, (first.returncode, first.stderr)
assert first.stdout == b"2025-01-03 USD 1.0299\n", first.stdout
assert second.returncode == first.returncode
assert second.stdout == first.stdout
```
