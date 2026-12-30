"""Review the internal consistency of a service-level decision package."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name, root):
    with (root / (name + '.csv')).open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    if not rows or any(None in row or not all(v and v.strip() for v in row.values()) for row in rows):
        raise ValueError(f'{name} has empty or malformed records')
    return rows


def review(root=ROOT):
    risks = read('risks', root)
    plan = read('roadmap', root)
    metrics = read('metrics', root)
    ids = {r['id'] for r in risks}
    if len(ids) != len(risks):
        raise ValueError('Duplicate risk ID')
    if any(r['risk_id'] not in ids for r in plan):
        raise ValueError('Roadmap references an unknown risk')
    if any(not 1 <= int(r['day']) <= 90 for r in plan):
        raise ValueError('Action falls outside the 90-day review')
    active = {r['id'] for r in risks if r['status'] != 'Closed'}
    if active - {r['risk_id'] for r in plan}:
        raise ValueError('Active risk without an action')
    if any(r['numerator'] == r['denominator'] for r in metrics):
        raise ValueError('Check the definition of the measure')
    return len(active), len(plan), len(metrics)


if __name__ == '__main__':
    print('{} active risks | {} milestones | {} measures'.format(*review()))
