import json,re,sys
from pathlib import Path
src=Path(sys.argv[1])
out=Path('prompts')
out.mkdir(exist_ok=True)
key=json.loads((src/'private.json').read_text())
swap=str.maketrans('AB','BA')
for arm in key['trial_order']:
    text=(src/(arm+'.txt')).read_text()
    changed,n=re.subn(r'(?m)^([\[(][XY][\])] )([ABCD])(?= t=)',lambda m:m[1]+m[2].translate(swap),text)
    assert n==32 and sum(a!=b for a,b in zip(text,changed))==16
    (out/(arm+'.txt')).write_text(changed)
for q in key['answers']:
    for v in q.values():v[1]=v[1].translate(swap)
(out/'private.json').write_text(json.dumps(key,indent=2))
