---
drydock_blueprint_id: af6b72ca-4cbb-4f6f-bc75-0740368928e8
drydock_core_id: af6b72ca-4cbb-4f6f-bc75-0740368928e8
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

### 001-dated-quotes-foundation-no-subcommand-exits-2
Measures FR-005 and T001: running `fxrates.py --data FILE` with no subcommand is a usage error that exits 2 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = subprocess.run(
        [sys.executable, entry, "--data", data],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 2, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-missing-data-option-exits-2
Measures FR-001 and FR-005: a `quote` invocation without `--data` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    result = subprocess.run(
        [sys.executable, entry, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 2, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-missing-file-exits-1
Measures T002 and FR-005: a `--data` FILE that does not exist makes the program exit 1 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "absent.csv")
    assert not os.path.exists(data)
    result = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 1, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-wrong-header-exits-3
Measures T002, FR-002 and FR-005: a FILE whose first line is not `date,currency,rate` is malformed, so the program exits 3 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"
assert os.path.isfile(os.path.abspath("fxrates_data.py")), "fxrates_data.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("day,ccy,fx\n2025-01-03,USD,1.0299\n")
    result = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 3, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-short-row-exits-3
Measures T002, FR-002 and FR-005: a data row that holds only two fields instead of date, currency and rate makes FILE malformed, so the program exits 3 even though the requested pair is otherwise valid.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"
assert os.path.isfile(os.path.abspath("fxrates_data.py")), "fxrates_data.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n2025-01-03,JPY\n")
    result = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 3, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```

### 001-dated-quotes-foundation-invalid-date-exits-2
Measures T003, FR-001 and FR-005: DATE must be a valid `YYYY-MM-DD` calendar date, so each non-padded, wrongly separated or calendar-invalid value (including 2025-02-29, which is not a leap day) exits 2 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

invalid_dates = ["2025-02-29", "2025-02-30", "2025-13-01", "2025-1-3", "2025/01/03"]

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for d in invalid_dates:
        result = subprocess.run(
            [sys.executable, entry, "--data", data, "quote", d, "USD"],
            cwd=tmp, capture_output=True, text=True, timeout=30,
        )
        assert result.returncode == 2, f"{d}: exit {result.returncode}"
        assert result.stdout == "", f"{d}: stdout {result.stdout!r}"
        assert result.stderr.strip() != "", f"{d}: no diagnostic on stderr"
```

### 001-dated-quotes-foundation-valid-date-accepted
Measures T003 and FR-001: a leap day (2024-02-29) and an ordinary valid date are accepted by DATE validation, so the program does not exit 2 for them; only the status is measured here because quote output belongs to a later node.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for d in ["2024-02-29", "2025-01-03"]:
        result = subprocess.run(
            [sys.executable, entry, "--data", data, "quote", d, "USD"],
            cwd=tmp, capture_output=True, text=True, timeout=30,
        )
        assert result.returncode in (0, 4, 5), f"{d}: exit {result.returncode}"
```

### 001-dated-quotes-foundation-invalid-currency-exits-2
Measures T003 and FR-001: CUR must be exactly three uppercase ASCII letters, so lowercase, too short, too long, digit-containing and non-ASCII values each exit 2 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

invalid_currencies = ["usd", "US", "USDX", "US1", "\u00dcSD"]

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for cur in invalid_currencies:
        result = subprocess.run(
            [sys.executable, entry, "--data", data, "quote", "2025-01-03", cur],
            cwd=tmp, capture_output=True, text=True, timeout=30,
        )
        assert result.returncode == 2, f"{cur!r}: exit {result.returncode}"
        assert result.stdout == "", f"{cur!r}: stdout {result.stdout!r}"
        assert result.stderr.strip() != "", f"{cur!r}: no diagnostic on stderr"
```

### 001-dated-quotes-foundation-valid-currency-accepted
Measures T003 and FR-001: a three-uppercase-ASCII-letter code (USD) is accepted by CUR validation, so the program does not exit 2 for it; only the status is measured here because quote output belongs to a later node.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode in (0, 4, 5), f"exit {result.returncode}"
```

### 001-dated-quotes-foundation-unknown-subcommand-exits-2
Measures T001 and FR-005: a subcommand other than `quote` is a usage error that exits 2 with empty standard output and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"

with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as fh:
        fh.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    result = subprocess.run(
        [sys.executable, entry, "--data", data, "frobnicate"],
        cwd=tmp, capture_output=True, text=True, timeout=30,
    )

assert result.returncode == 2, f"exit {result.returncode}"
assert result.stdout == "", repr(result.stdout)
assert result.stderr.strip() != "", "no diagnostic on stderr"
```
