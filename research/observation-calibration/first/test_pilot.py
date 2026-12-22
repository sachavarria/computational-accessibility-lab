"""Test the instrument with a fixture only. No actual model responses."""
import tempfile, json, re
from pathlib import Path
from pilot import build, score, arms
import sys
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'fixture'
    build(Path(sys.argv[1]),out,True)
    prompts=[(out/(k+'.txt')).read_text() for k in arms]
    assert len(set(prompts))==4
    assert len({re.sub(r'[\[(][XY][\])]', 'tag',p) for p in prompts})==1
    for text,axis in zip(prompts,[1,0,1,0]):
        for block in text.split('Block ')[1:]:
            lines=block.splitlines()[1:5]
            rows=[line.split() for line in lines]
            for row in rows:
                assert sum(r[0]==row[0] for r in rows)==2
                assert all((r[0]==row[0])==(r[axis+1]==row[axis+1]) for r in rows)
    key=json.loads((out/'private.json').read_text())['answers']
    def fake(label):
        return {arm:{'stop':'stop','text':'\n'.join(a[label or 'same_'+arm.split('_')[0]] for a in key)} for arm in arms}
    assert score(out,fake(None))
    assert not score(out,fake('correct'))
    assert not score(out,fake('same_tick'))
    bad=fake(None)
    bad[arms[0]]['stop']='length'
    try:score(out,bad)
    except ValueError:pass
    else:raise AssertionError('Cap must block interpretation')
    print('Instrument checks passed. All responses synthetic.')
