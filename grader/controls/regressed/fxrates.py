"""Control implementation (regressed: R01 quote leaks the history ordering). Hand-authored; never admitted as build input."""
import csv
import re
import sys
from datetime import date

HISTORY = True


def fail(code, message):
    print(f"error: {message}", file=sys.stderr)
    return code


def valid_date(text):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def load(path):
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    if not rows or rows[0] != ["date", "currency", "rate"]:
        raise ValueError("bad header")
    table = {}
    for row in rows[1:]:
        if len(row) != 3 or not valid_date(row[0]) or not re.fullmatch(r"[A-Z]{3}", row[1]):
            raise ValueError("bad row")
        table[(row[0], row[1])] = row[2]
    return table


def main(argv):
    if len(argv) < 3 or argv[0] != "--data":
        return fail(2, "usage: fxrates.py --data FILE quote|history ...")
    path, command, args = argv[1], argv[2], argv[3:]
    if command == "quote":
        if len(args) < 2 or not valid_date(args[0]):
            return fail(2, "usage")
        currencies = args[1:]
    elif HISTORY and command == "history":
        if len(args) != 3 or not valid_date(args[1]) or not valid_date(args[2]):
            return fail(2, "usage")
        currencies = args[:1]
        if args[1] > args[2]:
            return fail(2, "FROM is after TO")
    else:
        return fail(2, "unknown command")
    if not all(re.fullmatch(r"[A-Z]{3}", c) for c in currencies):
        return fail(2, "invalid currency")
    try:
        table = load(path)
    except OSError as exc:
        return fail(1, exc)
    except (ValueError, UnicodeDecodeError) as exc:
        return fail(3, exc)
    known = {cur for _, cur in table}
    if any(c not in known for c in currencies):
        return fail(5, "unknown currency")
    if command == "quote":
        day = args[0]
        if any((day, c) not in table for c in currencies):
            return fail(4, "no rate on that date")
        out = "".join(f"{day} {c} {table[(day, c)]}\n" for c in sorted(currencies))
    else:
        cur, start, end = args
        out = "".join(f"{d} {table[(d, c)]}\n" for d, c in sorted(table)
                      if c == cur and start <= d <= end)
    sys.stdout.buffer.write(out.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
