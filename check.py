"""Review the internal consistency of a service-level decision package."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = {
    'risks': {'id', 'service', 'scenario', 'owner', 'action', 'evidence', 'status'},
    'roadmap': {'day', 'risk_id', 'owner', 'deliverable', 'exit_condition'},
    'metrics': {'metric', 'numerator', 'denominator', 'owner', 'frequency', 'trigger'},
}
STATUSES = {'Open', 'In progress', 'Closed'}


def read(name, root):
    with (root / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames or []
        if not FIELDS[name].issubset(fields) or len(set(fields)) != len(fields):
            raise ValueError(f'{name} has missing or duplicate column names')
        rows = list(reader)
    if not rows or any(None in row or not all(v and v.strip() for v in row.values()) for row in rows):
        raise ValueError(f'{name} has empty or malformed records')
    return [{key: value.strip() for key, value in row.items()} for row in rows]


def review(root=ROOT):
    risks = read('risks', root)
    plan = read('roadmap', root)
    metrics = read('metrics', root)
    ids = {r['id'] for r in risks}
    if len(ids) != len(risks):
        raise ValueError('Duplicate risk ID')
    if any(r['status'] not in STATUSES for r in risks):
        raise ValueError('Risk status must be Open, In progress or Closed')
    if any(r['risk_id'] not in ids for r in plan):
        raise ValueError('Roadmap references an unknown risk')
    if any(not 1 <= int(r['day']) <= 90 for r in plan):
        raise ValueError('Action falls outside the 90-day review')
    active = {r['id'] for r in risks if r['status'] != 'Closed'}
    if active - {r['risk_id'] for r in plan}:
        raise ValueError('Active risk without an action')
    if any(r['numerator'].casefold() == r['denominator'].casefold() for r in metrics):
        raise ValueError('Check the definition of the measure')
    return len(active), len(plan), len(metrics)


if __name__ == '__main__':
    print('{} active risks | {} milestones | {} measures'.format(*review()))
