"""Check evidence, transcripts and item-level scoring without model inference."""
from pathlib import Path
import json,csv,hashlib,sys
from collections import Counter
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for line in Path('frozen.sha256').read_text().splitlines():
    digest,p=line.split()
    assert sha(Path(p))==digest
design=json.loads(Path('design.json').read_text())
tasks=design['tasks']
assert len(tasks)==len(set((t['block'],t['arm']) for t in tasks))==16
values={}
if len(sys.argv)>1:
    src=Path(sys.argv[1])
    assert sha(src)=='bcbe35ea6d100c636608b002cc67e3cfb339b7b254ccde65ce80aec37a495f9c'
    with src.open() as f:
        values={(int(r['t']),int(r['id'])):''.join(r[k] for k in ('received','signal','memory','effect')) for r in csv.DictReader(f)}
records=Path('evidence.txt').read_text().split('Block ')[1:]
assert len(records)==8
for i,block in enumerate(records,1):
    number,*rows,query=block.splitlines()
    assert int(number)==i and len(rows)==4
    for row in rows:
        group,letter,t,e,value=row.split()
        if values:assert values[int(t[2:]),int(e[3:])]==value
    a,b=[t['prompt'] for t in tasks if t['block']==i]
    assert a.split('. Return')[0]==b.split('. Return')[0]
    assert a.splitlines()[1:5]==b.splitlines()[1:5]==rows
    assert a.splitlines()[5].startswith(query+'.') and b.splitlines()[5].startswith(query+'.')
print('Eight paired inputs checked.', '32 records match source.' if values else '')
if not Path('items.csv').exists():sys.exit()
def load(name):
    p=Path('runs',name+'.json')
    record=json.loads(p.read_text())
    if p.with_suffix('.raw').exists():
        raw=json.loads(p.with_suffix('.raw').read_text())
        assert raw['choices'][0]['message']['content']==record['text']
        assert raw['choices'][0]['finish_reason']==record['stop']
    return record
with open('items.csv') as f:items=list(csv.DictReader(f))
assert len(items)==16
for item in items:
    i=int(item['block'])
    block=records[i-1].splitlines()
    coords={' '.join(r.split()[2:4]):r.split()[1] for r in block[1:5]}
    table={r.split()[1]:r.split()[-1] for r in block[1:5]}
    assert len(coords)==len(table)==len(set(table.values()))==4
    target=coords[block[5][5:]]
    assert item['target']==target and item['truth']==table[target]
    name=str(i)+'_'+item['arm']
    rec=load(name)
    assert len(rec['messages'])==1
    assert rec['messages'][0]['content']==next(t['prompt'] for t in tasks if i==t['block'] and t['arm']==item['arm'])
    if item['arm']=='delayed':
        assert 'source' not in rec['messages'][0]['content']
        second=load(name+'_source')
        assert second['parent']==sha(Path('runs',name+'.json'))
        assert second['messages']==rec['messages']+[{'role':'assistant','content':rec['text']},{'role':'user','content':design['follow']}]
        fields=rec['text'].split()+second['text'].split()
    else:fields=rec['text'].split()
    if item['bits'] and item['source']:
        assert fields==[item['bits'],item['source']]
        assert item['support']==str(table[item['source']]==item['bits'])
        assert item['correct']==str(table[target]==item['bits'])
        assert item['target_named']==str(target==item['source'])
print('First-turn isolation, saved answer hashes, follow-up histories and score checks passed.')
