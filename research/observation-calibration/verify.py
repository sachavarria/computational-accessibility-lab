"""Reconstruct the key from each prompt and the public world. No inference."""
from pathlib import Path
import csv,hashlib,json,re
base=Path(__file__).resolve().parent
world=base.parents[1]/'dist/accessibility/002/global.csv'
assert hashlib.sha256(world.read_bytes()).hexdigest()=='bcbe35ea6d100c636608b002cc67e3cfb339b7b254ccde65ce80aec37a495f9c'
with world.open() as f:
    data={(int(r['t']),int(r['id'])):''.join(r[x] for x in ['received','signal','memory','effect']) for r in csv.DictReader(f)}
for phase in ['first','matched','letters']:
    folder=base/phase
    key=json.loads((folder/'prompts/private.json').read_text())
    for line in (folder/'frozen.sha256').read_text().splitlines():
        digest,name=line.split()
        assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest
    replies=json.loads((folder/'responses.json').read_text())
    assert set(replies)==set(key['trial_order']) and len(replies)==4
    layouts=set()
    outputs=[]
    for arm,reply in replies.items():
        prompt=(folder/'prompts'/(arm+'.txt')).read_text()
        layouts.add(re.sub(r'\([XY]\)|\[[XY]\]','*',prompt))
        blocks=prompt.split('Block ')[1:]
        assert len(blocks)==8
        gold=[]
        for block,saved in zip(blocks,key['answers']):
            _,*lines,query=block.strip().splitlines()
            target=tuple(map(int,re.findall('[0-9]+',query)))
            records={}
            for line in lines:
                items=line.split()
                t,e=map(int,re.findall('[0-9]+',line)[:2])
                assert data[t,e]==items[-1]
                records[t,e]=items
            assert len(records)==len(set(r[-1] for r in records.values()))==4
            idx=1 if arm.startswith('entity') else 0
            for k,r in records.items():
                assert (k[idx]==target[idx])==(r[0]==records[target][0])
                role=('target' if phase!='first' else 'correct') if k==target else 'same_tick' if k[0]==target[0] else 'same_entity' if k[1]==target[1] else 'diagonal'
                assert saved[role]==([r[-1],r[1],*k] if phase!='first' else r[-1])
            gold.append(records[target][-1]+(' '+records[target][1] if phase!='first' else ''))
        actual=reply['text'].strip().splitlines()
        assert reply['stop']=='stop' and len(actual)==8
        if phase=='matched':
            assert reply['text'].count('  \n')==7
        if phase=='letters':
            original=(base/'matched/prompts'/(arm+'.txt')).read_text()
            assert re.sub(r'(?m)^(.{4})([AB])(?= t=)',lambda m:m[1]+{'A':'B','B':'A'}[m[2]],original)==prompt
        clean=[l.rstrip(' ') for l in actual]
        assert all(re.fullmatch('[01]{4}' if phase=='first' else '[01]{4} [ABCD]',l) for l in clean)
        print(phase,arm,'exact after trimming line ends',sum(a==g for a,g in zip(clean,gold)),'of 8')
        outputs.extend(zip(clean,gold))
    assert len(layouts)==1

    print('digits correct',sum(a[:4]==b[:4] for a,b in outputs),'joint correct',sum(a==b for a,b in outputs))
