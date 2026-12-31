"""Cross-check the fictional sales ledger with Python and SQLite."""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def reconcile(places, rows):
    sales = {}
    for row in rows:
        key = row["line_id"]
        if not key or row["venue"] not in places:
            raise ValueError("Missing line ID or unknown venue")
        if sales.setdefault(key, row) != row:
            raise ValueError("Conflicting versions for " + key)
    paid = [r for r in sales.values() if r["status"] == "Paid"]
    def summarize(items):
        return (len({x["order_id"] for x in items}),
                len({x["buyer"] for x in items}),
                sum(int(x["cents"]) for x in items))
    summary = [(v, *summarize([x for x in paid if x["venue"] == v]))
               for v in sorted(places)]
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE venues(venue TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE sales(line_id TEXT PRIMARY KEY, order_id TEXT, venue TEXT, buyer TEXT, status TEXT, cents INTEGER)")
        db.executemany("INSERT INTO venues VALUES (?)", [(v,) for v in places])
        db.executemany("INSERT INTO sales VALUES (:line_id,:order_id,:venue,:buyer,:status,:cents)", sales.values())
        output = db.execute((HERE / "report.sql").read_text(encoding="utf-8")).fetchall()
        if output != summary:
            raise ValueError(f"SQL {output} disagrees with Python {summary}")
        return output, summarize(paid)
    finally:
        db.close()

if __name__ == "__main__":
    places = [r["venue"] for r in load("venues.csv")]
    lines = load("lines.csv")
    expected = ([("East", 2, 2, 2000), ("South", 0, 0, 0), ("West", 1, 1, 2000)], (3, 2, 4000))
    result = reconcile(places, lines)
    if result != expected or reconcile(places, lines + lines[:1]) != result:
        raise SystemExit("Control totals or replay check failed")
    for record in result[0]:
        print(*record)
    print("All", *result[1])
    try:
        reconcile(places, lines + [dict(lines[0], cents="999")])
    except ValueError as exc:
        if not str(exc).startswith("Conflicting versions"):
            raise
    else:
        raise SystemExit("A conflicting duplicate escaped validation")
    print("Totals, SQL parity, exact replay and conflict checks passed.")
