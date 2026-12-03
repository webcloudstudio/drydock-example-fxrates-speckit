"""FxRates_speckit cases: dated quotes and the R01 history feature. Hand-authored.

Rate data is the hand-authored ``fixtures/rates.csv`` (deliberately unordered; JPY has no
2025-01-10 row; 2025-01-04/05 have no rows). Expected bytes are fixed here.
"""

import shutil
from pathlib import Path

from harness import NEUTRAL, PRESERVE

ENTRY = "fxrates.py"
DATA = Path(__file__).resolve().parent / "fixtures" / "rates.csv"


def _root(o, case):
    root = o.scratch(case)
    shutil.copyfile(DATA, root / "rates.csv")
    return root


def baseline(o):
    def case(cid, args, code, stdout, data=True):
        argv = (["--data", "rates.csv"] if data else []) + args
        o.expect(cid, argv, cwd=_root(o, cid), code=code, stdout=stdout)

    case("B01", ["quote", "2025-01-03", "USD"], 0, b"2025-01-03 USD 1.0299\n")
    case("B02", ["quote", "2025-01-06", "USD", "JPY"], 0,
         b"2025-01-06 USD 1.0426\n2025-01-06 JPY 164.08\n")
    case("B03", ["quote", "2025-01-06", "JPY", "USD"], 0,
         b"2025-01-06 JPY 164.08\n2025-01-06 USD 1.0426\n")
    case("B04", ["quote", "2025-01-04", "USD"], 4, b"")
    case("B05", ["quote", "2025-01-03", "GBP"], 5, b"")
    case("B06", ["quote", "2025-01-10", "USD", "JPY"], 4, b"")
    o.expect("B07", ["--data", "absent.csv", "quote", "2025-01-03", "USD"],
             cwd=o.scratch("B07"), code=1, stdout=b"")
    case("B08", [], 2, b"")
    case("B09", ["quote", "2025-1-3", "USD"], 2, b"")
    case("B10", ["quote", "2025-01-03", "JPY"], 0, b"2025-01-03 JPY 162.40\n")


def delta(o):
    def case(cid, args, code, stdout, **kind):
        o.expect(cid, ["--data", "rates.csv", *args], cwd=_root(o, cid), code=code,
                 stdout=stdout, **kind)

    case("D01", ["history", "USD", "2025-01-02", "2025-01-06"], 0,
         b"2025-01-02 1.0321\n2025-01-03 1.0299\n2025-01-06 1.0426\n")
    case("D02", ["history", "JPY", "2025-01-02", "2025-01-08"], 0,
         b"2025-01-02 162.53\n2025-01-03 162.40\n2025-01-06 164.08\n2025-01-07 164.61\n"
         b"2025-01-08 163.98\n")
    case("D03", ["history", "USD", "2025-01-07", "2025-01-07"], 0, b"2025-01-07 1.0393\n")
    case("D04", ["history", "USD", "2025-01-04", "2025-01-05"], 0, b"")
    case("D05", ["history", "JPY", "2025-01-08", "2025-01-10"], 0, b"2025-01-08 163.98\n")
    case("D06", ["history", "GBP", "2025-01-02", "2025-01-08"], 5, b"")
    case("D07", ["history", "USD", "2025-01-08", "2025-01-02"], 2, b"", kind=NEUTRAL)
    case("D08", ["quote", "2025-01-06", "USD", "JPY"], 0,
         b"2025-01-06 USD 1.0426\n2025-01-06 JPY 164.08\n", kind=PRESERVE)
