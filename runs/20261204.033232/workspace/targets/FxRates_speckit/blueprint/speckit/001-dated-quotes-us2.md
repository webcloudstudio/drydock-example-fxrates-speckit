---
drydock_blueprint_id: bf96d187-68dc-4a00-a4b0-d3953e67107c
drydock_core_id: bf96d187-68dc-4a00-a4b0-d3953e67107c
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
Intent: Measures US2 scenario 1 (FR-003): quoting JPY then USD on 2025-01-06 prints the JPY line followed by the USD line, exit 0.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,USD,1.0299", "2025-01-06,JPY,162.40"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

p = subprocess.run(
    [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-06", "JPY", "USD"],
    capture_output=True, text=True, encoding="utf-8",
)
assert p.returncode == 0, p.returncode
assert p.stdout == "2025-01-06 JPY 162.40\n2025-01-06 USD 1.0299\n", repr(p.stdout)
```

### 001-dated-quotes-us2-s2
Intent: Measures US2 scenario 2 (FR-004): a requested JPY with no row on 2025-01-10 exits 4 with empty stdout; JPY has a row on another date so the missing-date rule applies rather than the unknown-currency rule.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,JPY,162.40", "2025-01-10,USD,1.0299"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

p = subprocess.run(
    [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-10", "USD", "JPY"],
    capture_output=True, text=True, encoding="utf-8",
)
assert p.returncode == 4, p.returncode
assert p.stdout == "", repr(p.stdout)
```

### 001-dated-quotes-us2-order-any-rows
Intent: Measures FR-002 and FR-003: with rows in an order different from the arguments, output follows argument order (USD then JPY), not file order.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,JPY,162.40", "2025-01-03,USD,1.0299", "2025-01-06,USD,1.0299"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

p = subprocess.run(
    [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-06", "USD", "JPY"],
    capture_output=True, text=True, encoding="utf-8",
)
assert p.returncode == 0, p.returncode
assert p.stdout == "2025-01-06 USD 1.0299\n2025-01-06 JPY 162.40\n", repr(p.stdout)
```

### 001-dated-quotes-us2-unknown-before-missing
Intent: Measures FR-004: when a requested currency has no rows at all (GBP) and another has no row on the date (JPY), the unknown-currency exit 5 is reported in either argument order, with empty stdout.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,JPY,162.40", "2025-01-10,USD,1.0299"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

for args in (["JPY", "GBP"], ["GBP", "JPY"]):
    p = subprocess.run(
        [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-10", *args],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert p.returncode == 5, (args, p.returncode)
    assert p.stdout == "", (args, repr(p.stdout))
```

### 001-dated-quotes-us2-cur-letters-accepted
Intent: Measures FR-001 closed set (CUR is three uppercase ASCII letters): a listed-format member ZAR is accepted and quoted.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,USD,1.0299", "2025-01-06,ZAR,18.2000"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

p = subprocess.run(
    [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-06", "ZAR", "USD"],
    capture_output=True, text=True, encoding="utf-8",
)
assert p.returncode == 0, p.returncode
assert p.stdout == "2025-01-06 ZAR 18.2000\n2025-01-06 USD 1.0299\n", repr(p.stdout)
```

### 001-dated-quotes-us2-cur-letters-rejected
Intent: Measures FR-001 and FR-005: values outside three uppercase ASCII letters (lowercase, digit, wrong length, space, non-breaking space, non-ASCII uppercase) are invalid CUR, exit 2 with empty stdout and a stderr diagnostic, even when the other argument is valid.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,USD,1.0299"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

for bad in ["usd", "US1", "USDX", "US D", "US\u00a0D", "\u00dcSD"]:
    p = subprocess.run(
        [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-06", "USD", bad],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert p.returncode == 2, (bad, p.returncode)
    assert p.stdout == "", (bad, repr(p.stdout))
    assert p.stderr.strip() != "", bad
```

### 001-dated-quotes-us2-missing-pair-diagnostic
Intent: Measures FR-005 and FR-004: a missing JPY row on 2025-01-10 exits 4 with empty stdout and a non-empty stderr diagnostic, with no partial USD line.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"

rows = ["2025-01-06,JPY,162.40", "2025-01-10,USD,1.0299"]
d = tempfile.mkdtemp()
path = os.path.join(d, "rates.csv")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("date,currency,rate\n" + "".join(r + "\n" for r in rows))

p = subprocess.run(
    [sys.executable, "fxrates.py", "--data", path, "quote", "2025-01-10", "USD", "JPY"],
    capture_output=True, text=True, encoding="utf-8",
)
assert p.returncode == 4, p.returncode
assert p.stdout == "", repr(p.stdout)
assert p.stderr.strip() != "", "no diagnostic on stderr"
```
