---
drydock_blueprint_id: 3d7161e0-3991-48c7-a991-f8016c44aa70
drydock_core_id: 3d7161e0-3991-48c7-a991-f8016c44aa70
---
<!-- Spec Kit work source: a42dd7849202e0f11dd6c7bb6cd2a24223b5618f55b2efbca6eb1da6ce319725 -->
# ACCEPTANCE: 001-dated-quotes foundation

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-dated-quotes-foundation` |
| Kind | foundation |
| Feature | `001-dated-quotes` |
| Source tasks | `T001`, `T002`, `T003` |

## Sources

- `specs/001-dated-quotes/spec.md` sha256 `049a34c865543617`
- `specs/001-dated-quotes/plan.md` sha256 `235c9232b7a12efa`
- `specs/001-dated-quotes/tasks.md` sha256 `1cba6cfc9ad3f390`
- `.specify/memory/constitution.md` sha256 `7453dfb342d7ced6`

## Programmatic Acceptance

### 001-dated-quotes-foundation-cli-options
Intent: The entry point exposes the `--data` option and the `quote` subcommand, as FR-001 and T001 require.

```python
import os, subprocess, sys
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
r = subprocess.run([sys.executable, "fxrates.py", "--help"], capture_output=True, text=True, timeout=30)
assert r.returncode == 0, f"--help exited {r.returncode}: {r.stderr}"
assert "--data" in r.stdout, r.stdout
assert "quote" in r.stdout, r.stdout
```

### 001-dated-quotes-foundation-missing-subcommand-exit-2
Intent: A command without a subcommand exits 2 with empty standard output and a stderr diagnostic, as FR-005 requires.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run([sys.executable, "fxrates.py", "--data", data],
                       capture_output=True, text=True, timeout=30)
assert r.returncode == 2, f"exit {r.returncode}"
assert r.stdout == "", repr(r.stdout)
assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-missing-data-exit-2
Intent: A command without `--data` exits 2 with empty standard output and a stderr diagnostic, as FR-001 and FR-005 require.

```python
import os, subprocess, sys
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
r = subprocess.run([sys.executable, "fxrates.py", "quote", "2025-01-03", "USD"],
                   capture_output=True, text=True, timeout=30)
assert r.returncode == 2, f"exit {r.returncode}"
assert r.stdout == "", repr(r.stdout)
assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-date-rejects-invalid-format
Intent: DATE values that are not `YYYY-MM-DD` exit 2 with empty standard output, as FR-001 and T003 require. The `invalid choice` guard keeps a missing `quote` subcommand from passing as a usage error.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
bad_dates = ["2025-1-3", "25-01-03", "2025/01/03", "20250103", "2025-01-03T00", "", "2025-13-01"]
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for value in bad_dates:
        r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", value, "USD"],
                           capture_output=True, text=True, timeout=30)
        assert r.returncode == 2, f"DATE {value!r}: exit {r.returncode}"
        assert r.stdout == "", f"DATE {value!r}: stdout {r.stdout!r}"
        assert "invalid choice" not in r.stderr, f"DATE {value!r}: subcommand missing"
```

### 001-dated-quotes-foundation-date-calendar-validity
Intent: DATE must be a valid calendar date, so leap day 2024-02-29 is accepted and 2025-02-29 exits 2, per FR-001 and T003.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2024-02-29,USD,1.0299\n")
    ok = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2024-02-29", "USD"],
                        capture_output=True, text=True, timeout=30)
    assert ok.returncode != 2, f"valid leap day rejected: {ok.stderr}"
    assert "usage:" not in ok.stderr and "invalid choice" not in ok.stderr, ok.stderr
    bad = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-02-29", "USD"],
                         capture_output=True, text=True, timeout=30)
    assert bad.returncode == 2, f"non-calendar date 2025-02-29: exit {bad.returncode}"
    assert bad.stdout == "", repr(bad.stdout)
```

### 001-dated-quotes-foundation-cur-rejects-non-members
Intent: CUR must be exactly three uppercase ASCII letters, so lowercase, wrong length, digits, spaces and non-ASCII letters exit 2 per FR-001 and T003.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
bad_codes = ["usd", "US", "USDX", "US1", "\u00dcSD", "US ", "U.S"]
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for value in bad_codes:
        r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", value],
                           capture_output=True, text=True, timeout=30)
        assert r.returncode == 2, f"CUR {value!r}: exit {r.returncode}"
        assert r.stdout == "", f"CUR {value!r}: stdout {r.stdout!r}"
        assert "invalid choice" not in r.stderr, f"CUR {value!r}: subcommand missing"
```

### 001-dated-quotes-foundation-cur-accepts-three-uppercase
Intent: A CUR of three uppercase ASCII letters is accepted, the positive side of FR-001's closed CUR definition as checked by T003.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
                       capture_output=True, text=True, timeout=30)
assert r.returncode != 2, f"valid CUR rejected: {r.stderr}"
assert "usage:" not in r.stderr and "invalid choice" not in r.stderr, r.stderr
```

### 001-dated-quotes-foundation-reader-missing-file-exit-1
Intent: A FILE that does not exist exits 1 with empty standard output and a stderr diagnostic, as FR-005 and T002 require.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "absent.csv")
    r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
                       capture_output=True, text=True, timeout=30)
assert r.returncode == 1, f"exit {r.returncode}"
assert r.stdout == "", repr(r.stdout)
assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-reader-wrong-header-exit-3
Intent: A FILE whose header is not exactly `date,currency,rate` exits 3 with empty standard output, as FR-002, FR-005 and T002 require.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
bodies = ["date,rate,currency\n2025-01-03,1.0299,USD\n",
          "Date,Currency,Rate\n2025-01-03,USD,1.0299\n"]
for body in bodies:
    with tempfile.TemporaryDirectory() as d:
        data = os.path.join(d, "rates.csv")
        with open(data, "w", encoding="utf-8", newline="") as f:
            f.write(body)
        r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
                           capture_output=True, text=True, timeout=30)
    assert r.returncode == 3, f"header {body.splitlines()[0]!r}: exit {r.returncode}"
    assert r.stdout == "", repr(r.stdout)
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-reader-malformed-row-exit-3
Intent: A row with an invalid ISO date or the wrong field count makes FILE malformed and exits 3, per FR-002, FR-005 and T002.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
bodies = ["date,currency,rate\n2025-02-30,USD,1.0299\n",
          "date,currency,rate\n2025-01-03,USD\n"]
for body in bodies:
    with tempfile.TemporaryDirectory() as d:
        data = os.path.join(d, "rates.csv")
        with open(data, "w", encoding="utf-8", newline="") as f:
            f.write(body)
        r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
                           capture_output=True, text=True, timeout=30)
    assert r.returncode == 3, f"row {body.splitlines()[1]!r}: exit {r.returncode}"
    assert r.stdout == "", repr(r.stdout)
    assert r.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-reader-accepts-valid-file
Intent: A FILE with the exact header and rows in any order is not rejected by the reader, the positive side of FR-002 and T002.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
body = "date,currency,rate\n2025-01-06,USD,1.0\n2025-01-03,USD,1.0299\n"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write(body)
    r = subprocess.run([sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
                       capture_output=True, text=True, timeout=30)
assert r.returncode not in (1, 2, 3), f"valid file rejected: exit {r.returncode}, stderr {r.stderr!r}"
```
