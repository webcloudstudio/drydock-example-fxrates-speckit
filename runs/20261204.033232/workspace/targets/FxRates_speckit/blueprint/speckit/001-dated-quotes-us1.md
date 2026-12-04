---
drydock_blueprint_id: 8d296d49-86ac-4095-aa6e-6771445d2b3d
drydock_core_id: 8d296d49-86ac-4095-aa6e-6771445d2b3d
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
Measures FR-003 and scenario s1: `quote 2025-01-03 USD` on a file with `2025-01-03,USD,1.0299` prints exactly `2025-01-03 USD 1.0299\n` with exit 0.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "2025-01-03 USD 1.0299\n", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-s2
Measures FR-003 and scenario s2: the rate `162.40` is printed as written, keeping the trailing zero.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,JPY,162.40\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "JPY"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "2025-01-03 JPY 162.40\n", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-s3
Measures FR-004 and scenario s3: a currency with a row, but no row on the requested date, exits 4 with empty stdout.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-04", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 4, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-s4
Measures FR-004 and scenario s4: a currency with no rows in the file exits 5 with empty stdout.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "GBP"],
        capture_output=True, text=True,
    )
    assert r.returncode == 5, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-d1
Measures FR-004: unknown currencies are reported before missing dates. Here GBP has no rows and the date 2025-01-04 is also absent, so the exit must be 5, not 4.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-04", "GBP"],
        capture_output=True, text=True,
    )
    assert r.returncode == 5, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-d2
Measures FR-004 and the edge case "No partial output is written when any requested quote fails": when the first currency resolves and the second fails with exit 4, nothing is written to stdout.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-10,USD,1.0300\n2025-01-09,JPY,160.00\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-10", "USD", "JPY"],
        capture_output=True, text=True,
    )
    assert r.returncode == 4, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
```

### 001-dated-quotes-us1-d3
Measures FR-005 and FR-001: an invalid calendar date (`2025-02-30`) is a usage error. Exit must be 2 with empty stdout and a non-empty stderr diagnostic.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-02-30", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 2, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-us1-d4
Measures FR-001: CUR must be three uppercase ASCII letters. Lowercase `usd` is an invalid CUR, so exit must be 2 with empty stdout.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "usd"],
        capture_output=True, text=True,
    )
    assert r.returncode == 2, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-us1-d5
Measures FR-005: a missing FILE exits 1 with empty stdout and a diagnostic on stderr. Distinct from exit 2, which the runtime also produces for a missing script, so the entry-file existence assertion comes first.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "does-not-exist.csv")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 1, f"exit {r.returncode}, stderr={r.stderr!r}"
    assert r.stdout == "", f"stdout={r.stdout!r}"
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-us1-d6
Measures FR-002 and SC-002: a file with rows in any order must resolve each lookup identically, and repeating the command yields identical output.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "entry file fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-06,USD,1.0310\n2025-01-03,USD,1.0299\n2025-01-06,JPY,161.20\n")
    cmd = [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"]
    r1 = subprocess.run(cmd, capture_output=True, text=True)
    r2 = subprocess.run(cmd, capture_output=True, text=True)
    assert r1.returncode == 0, f"exit {r1.returncode}, stderr={r1.stderr!r}"
    assert r1.stdout == "2025-01-03 USD 1.0299\n", f"stdout={r1.stdout!r}"
    assert (r1.returncode, r1.stdout) == (r2.returncode, r2.stdout), "repeated run differs"
```
