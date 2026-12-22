"""Regenerate the fixed worksheet with Python 3."""
import json
import random
from pathlib import Path

intro = """I would like you to participate in a small blind research exercise involving information retrieval.

You will be presented with four rows of information and a retrieval request.

Your task is to identify which row satisfies the request.

Please use only the information presented in each individual exercise. Additional context about the origin of the digits and the purpose of the research has been intentionally withheld.

Return only the requested row letter. Do not provide an explanation, interpretation, or commentary.

Thank you for participating.

Matching X or Y marks indicate pairs."""
rows = dict(D='[Y] D t=03 id=05 0100', C='[X] C t=02 id=04 1000',
            A='[X] A t=03 id=04 0100', B='[Y] B t=02 id=05 1000')
questions = {'time':'t=03 and id=05', 'group':'the group marker [Y] and the ending digits 0100'}
trials = []
for pos in range(4):
    order = 'CAB'[:pos]+'D'+'CAB'[pos:]
    table = '\n'.join(rows[k] for k in order)
    for task, query in questions.items():
        parts = ('t=03','id=05') if task=='time' else ('[Y]', '0100')
        hits = [{k for k in order if s in rows[k].split()} for s in parts]
        assert all(len(h)==2 for h in hits) and hits[0]&hits[1]=={'D'}
        prompt = f'{intro}\n\n{table}\n\nWhich row has both {query}?\n\nReturn only the row letter (A, B, C or D).'
        trials.append(dict(position=pos+1, order=order, task=task, prompt=prompt))
random.Random(20261222).shuffle(trials)
Path('trials.json').write_text(json.dumps(trials,indent=2)+'\n')
