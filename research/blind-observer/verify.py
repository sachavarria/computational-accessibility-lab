"""Check reported letters against the worksheet and archived first-turn answers."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
runs = root.parent / 'source-timing' / 'runs'
with (root / 'responses.csv').open() as f:
    responses = list(csv.DictReader(f))
assert len(responses) == 8
print('Block | Saved | Match | Reported | Later | Requested')
for i, record in enumerate(responses, 1):
    assert int(record['block']) == i
    first = json.loads((runs / f'{i}_delayed.json').read_text())
    later = json.loads((runs / f'{i}_delayed_source.json').read_text())['text'].strip()
    intro, *rows, question = first['messages'][0]['content'].splitlines()
    bits = first['text'].strip()
    worksheet = (root / 'prompts' / f'{i:02}.txt').read_text()
    assert worksheet.splitlines()[:7] == [intro, *rows, '', 'Saved digits: ' + bits]
    assert len(rows) == 4
    match, = [r.split()[1] for r in rows if r.split()[-1] == bits]
    target, = [r.split() for r in rows if r.split()[2:4] == question.split('.')[0].split()[1:]]
    reported = record['reported_letter']
    print(i, bits, match, reported, later, target[1], target[-1])
    assert reported == match
