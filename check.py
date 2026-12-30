import csv
from pathlib import Path


def load(name):
    with Path(name + ".csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert rows and all(None not in r and all(r.values()) for r in rows)
    return rows


risks = load("risks")
ids = {r["id"] for r in risks}
assert len(ids) == len(risks)
assert all(r["risk_id"] in ids for r in load("roadmap"))
assert all(r["denominator"] for r in load("metrics"))
