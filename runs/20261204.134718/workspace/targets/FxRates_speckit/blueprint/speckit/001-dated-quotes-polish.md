---
drydock_blueprint_id: 0b3cca67-216a-4a52-aeb7-f7dd84be30ea
drydock_core_id: 0b3cca67-216a-4a52-aeb7-f7dd84be30ea
---
<!-- Spec Kit work source: a42dd7849202e0f11dd6c7bb6cd2a24223b5618f55b2efbca6eb1da6ce319725 -->
# ACCEPTANCE: 001-dated-quotes polish

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-dated-quotes-polish` |
| Kind | polish |
| Feature | `001-dated-quotes` |
| Source tasks | `T008` |

## Sources

- `specs/001-dated-quotes/spec.md` sha256 `049a34c865543617`
- `specs/001-dated-quotes/plan.md` sha256 `235c9232b7a12efa`
- `specs/001-dated-quotes/tasks.md` sha256 `1cba6cfc9ad3f390`
- `.specify/memory/constitution.md` sha256 `7453dfb342d7ced6`

## Programmatic Acceptance

### 001-dated-quotes-polish-readme-command-form
Intent: Verifies T008 documents the CLI command form required by FR-001 (`--data FILE quote DATE CUR [CUR ...]`).

```python
import os
assert os.path.isfile("README.md"), "README.md is missing"
text = open("README.md", encoding="utf-8").read()
norm = " ".join(text.split())
assert "fxrates.py" in norm, "README does not name fxrates.py"
assert "--data" in norm, "README does not document --data"
assert "quote DATE CUR" in norm, "README does not document the quote DATE CUR form"
```

### 001-dated-quotes-polish-readme-data-format
Intent: Verifies T008 documents the data file contract in FR-002 (UTF-8 CSV, header `date,currency,rate`, rows in any order).

```python
import os
assert os.path.isfile("README.md"), "README.md is missing"
text = open("README.md", encoding="utf-8").read()
lower = text.lower()
assert "date,currency,rate" in text, "README does not state the header date,currency,rate"
assert "utf-8" in lower, "README does not state the UTF-8 encoding"
assert "any order" in lower, "README does not state that rows may appear in any order"
```

### 001-dated-quotes-polish-readme-output-format
Intent: Verifies T008 documents the output line `DATE CUR RATE` and that RATE is printed exactly as written (FR-003, SC-001).

```python
import os
assert os.path.isfile("README.md"), "README.md is missing"
text = open("README.md", encoding="utf-8").read()
lower = text.lower()
assert "DATE CUR RATE" in text, "README does not document the DATE CUR RATE output line"
assert "exactly as written" in lower or "as written" in lower, "README does not state that the rate is printed as written"
```

### 001-dated-quotes-polish-readme-exit-codes
Intent: Verifies T008 documents each exit code from FR-004 and FR-005 (1 missing or unreadable file, 2 usage error, 3 malformed file, 4 missing date, 5 unknown currency).

```python
import os, re
assert os.path.isfile("README.md"), "README.md is missing"
lines = open("README.md", encoding="utf-8").read().lower().splitlines()
expected = {
    "1": ("missing", "unreadable"),
    "2": ("usage", "invalid"),
    "3": ("malformed",),
    "4": ("date",),
    "5": ("currency",),
}
for code, keywords in expected.items():
    found = any(
        re.search(r"(?<![\w.])" + code + r"(?![\w.])", line) and any(k in line for k in keywords)
        for line in lines
    )
    assert found, f"README does not document exit code {code} with its condition"
```

### 001-dated-quotes-polish-currency-closed-set
Intent: Measures both sides of the FR-001 closed set (CUR is exactly three uppercase ASCII letters): `USD` is accepted, while `usd`, `US`, `US1` and a non-ASCII `ÜSD` are rejected with exit 2, empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, "--data", data, "quote", *args],
            cwd=tmp, capture_output=True, text=True,
        )

    ok = run("2025-01-03", "USD")
    assert ok.returncode == 0 and ok.stdout == "2025-01-03 USD 1.0299\n", (ok.returncode, ok.stdout, ok.stderr)
    for bad in ["usd", "US", "US1", "\u00dcSD"]:
        r = run("2025-01-03", bad)
        assert r.returncode == 2 and r.stdout == "" and r.stderr.strip(), (bad, r.returncode, r.stdout, r.stderr)
```

### 001-dated-quotes-polish-exact-rate-text
Intent: Verifies SC-001 and FR-003 with a rate whose trailing zeros must survive: the output is `DATE CUR RATE` with single spaces and a final LF, and the rate text is byte-identical to the file.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.50000\n")
    r = subprocess.run(
        [sys.executable, entry, "--data", data, "quote", "2025-01-03", "USD"],
        cwd=tmp, capture_output=True,
    )
    assert r.returncode == 0, (r.returncode, r.stderr)
    assert r.stdout == b"2025-01-03 USD 1.50000\n", r.stdout
```

### 001-dated-quotes-polish-repeat-identical
Intent: Verifies SC-002: repeating a multi-currency command over an unchanged file produces identical stdout and exit status.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("fxrates.py")
assert os.path.isfile(entry), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    data = os.path.join(tmp, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-06,USD,1.0310\n2025-01-06,JPY,162.40\n")
    cmd = [sys.executable, entry, "--data", data, "quote", "2025-01-06", "JPY", "USD"]
    first = subprocess.run(cmd, cwd=tmp, capture_output=True)
    second = subprocess.run(cmd, cwd=tmp, capture_output=True)
    assert first.returncode == 0, (first.returncode, first.stderr)
    assert first.stdout == b"2025-01-06 JPY 162.40\n2025-01-06 USD 1.0310\n", first.stdout
    assert second.returncode == first.returncode and second.stdout == first.stdout, (second.stdout, first.stdout)
```
