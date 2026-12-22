import csv,json,hashlib,re,sys
from pathlib import Path
from collections import Counter
design=json.loads(Path('design.json').read_text())
out=Path(sys.argv[1] if len(sys.argv)>1 else 'runs')
def read(name,messages):
    path=out/(name+'.json')
    if not path.exists():return ''
    d=json.loads(path.read_text())
    assert d['messages']==messages
    if 'parent' in d:assert d['parent']==hashlib.sha256((out/(name.split('_source')[0]+'.json')).read_bytes()).hexdigest()
    return d['text'] if d.get('stop')=='stop' else ''
results={}
for task in design['tasks']:
    i,arm,prompt=task.values()
    name=f'{i}_{arm}'
    msgs=[dict(role='user',content=prompt)]
    text=read(name,msgs)
    if arm=='joint':
        m=re.fullmatch(r'([01]{4})[ \t]+([ABCD])',text.strip())
        bits,label=m.groups() if m else ('','')
    else:
        bits=text.strip() if re.fullmatch('[01]{4}',text.strip()) else ''
        follow=read(name+'_source',msgs+[dict(role='assistant',content=text),dict(role='user',content=design['follow'])]).strip()
        label=follow if re.fullmatch('[ABCD]',follow) else ''
    rows={k:(coord,v) for k,coord,v in re.findall(r'\] ([ABCD]) (t=\d+ id=\d+) ([01]{4})',prompt)}
    assert len(rows)==len(set(v for _,v in rows.values()))==4
    coord=re.search(r'Copy (t=\d+ id=\d+)',prompt)[1]
    target,= [k for k,(c,v) in rows.items() if c==coord]
    truth=rows[target][1]
    results[i,arm]=dict(block=i,arm=arm,truth=truth,target=target,bits=bits,source=label,
        correct=bits==truth if bits else None,support=rows[label][1]==bits if label and bits else None,
        target_named=label==target if label else None)
with open('items.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=results[1,'joint'].keys(),lineterminator='\n')
    w.writeheader()
    for key in sorted(results):w.writerow(results[key])
for arm in ['joint','delayed']:
    print(arm,Counter((r['correct'],r['support'],r['target_named']) for r in results.values() if r['arm']==arm))
pairs=[(results[i,'joint'],results[i,'delayed']) for i in range(1,9)]
print('joint correct, delayed correct, digits changed:',Counter((j['correct'],d['correct'],j['bits']!=d['bits']) for j,d in pairs if j['bits'] and d['bits']))
