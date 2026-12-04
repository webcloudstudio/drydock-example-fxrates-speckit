---
drydock_blueprint_id: f9dff57f-1940-43d2-858b-793a50c6f691
drydock_core_id: f9dff57f-1940-43d2-858b-793a50c6f691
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

### 001-dated-quotes-polish-readme-cli-form
Intent: Measures FR-001 and T008: `README.md` documents the CLI form, the DATE format and the CUR rule.

```python
import os

assert os.path.isfile("README.md"), "README.md is missing"
text = open("README.md", encoding="utf-8").read()
assert "python fxrates.py --data FILE quote DATE CUR [CUR ...]" in text, "CLI form not documented"
assert "YYYY-MM-DD" in text, "DATE format not documented"
assert "uppercase" in text.lower() and "ascii" in text.lower(), "CUR rule not documented"
```

### 001-dated-quotes-polish-readme-data-format
Intent: Measures FR-002 and T008: `README.md` documents the required header and the UTF-8 encoding of the data file.

```python
import os

assert os.path.isfile("README.md"), "README.md is missing"
text = open("README.md", encoding="utf-8").read()
assert "date,currency,rate" in text, "header line not documented"
assert "UTF-8" in text, "UTF-8 encoding not documented"
```

### 001-dated-quotes-polish-readme-exit-codes
Intent: Measures FR-004 and FR-005 and T008: `README.md` documents exit codes 1 through 5, each on a line that states its meaning.

```python
import os, re

assert os.path.isfile("README.md"), "README.md is missing"
lines = open("README.md", encoding="utf-8").read().splitlines()
keywords = {
    "1": "file",
    "2": "usage",
    "3": "malformed",
    "4": "date",
    "5": "currenc",
}
for code, keyword in keywords.items():
    found = any(
        re.search(rf"\b{code}\b", line)
        and "exit" in line.lower()
        and keyword in line.lower()
        for line in lines
    )
    assert found, f"exit code {code} with meaning '{keyword}' not documented"
```

### 001-dated-quotes-polish-cur-listed-form-accepted
Intent: Measures FR-001 (CUR is three uppercase ASCII letters): the listed member `USD` is accepted and produces a quote line with exit 0.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "USD"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, f"exit {r.returncode}"
    assert r.stdout == "2025-01-03 USD 1.0299\n", repr(r.stdout)
```

### 001-dated-quotes-polish-cur-outside-set-rejected
Intent: Measures FR-001 and FR-005 (CUR is three uppercase ASCII letters): lowercase, non-ASCII uppercase and four-letter values are not members and fail with exit 2, empty stdout and a stderr diagnostic.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,USD,1.0299\n")
    for cur in ["usd", "\u00DCSD", "USDX"]:
        r = subprocess.run(
            [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", cur],
            capture_output=True, text=True,
        )
        assert r.returncode == 2, f"{cur!r}: exit {r.returncode}"
        assert r.stdout == "", f"{cur!r}: stdout not empty"
        assert r.stderr != "", f"{cur!r}: no diagnostic on stderr"
```

### 001-dated-quotes-polish-rate-text-trailing-zeros
Intent: Measures FR-003 and SC-001: a rate written as `162.40` is printed as `162.40`, keeping the trailing zero exactly as written in the file.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("fxrates.py"), "fxrates.py is missing"
with tempfile.TemporaryDirectory() as d:
    data = os.path.join(d, "rates.csv")
    with open(data, "w", encoding="utf-8", newline="") as f:
        f.write("date,currency,rate\n2025-01-03,JPY,162.40\n")
    r = subprocess.run(
        [sys.executable, "fxrates.py", "--data", data, "quote", "2025-01-03", "JPY"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, f"exit {r.returncode}"
    assert r.stdout == "2025-01-03 JPY 162.40\n", repr(r.stdout)
```
