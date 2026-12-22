from pathlib import Path
import csv,hashlib,json,random,sys
source=Path(sys.argv[1])
digest=hashlib.sha256(source.read_bytes()).hexdigest()
assert digest=='bcbe35ea6d100c636608b002cc67e3cfb339b7b254ccde65ce80aec37a495f9c'
with source.open() as f:
    D={(int(r['t']),int(r['id'])):''.join(r[k] for k in ('received','signal','memory','effect')) for r in csv.DictReader(f)}
items=list(csv.DictReader(open('possible-future-probes.csv')))
assert len(items)==len(set(r['target'] for r in items))==8
rng=random.Random(30032)
arms=['entity_round','entity_square','tick_round','tick_square']
rng.shuffle(arms)
labels=list(range(4))*2
rng.shuffle(labels)
roles=['target','same_entity','same_tick','diagonal']
out=Path('prompts')
answers=[]
for j,r in enumerate(items):
    t,e=int(r['t']),int(r['id'])
    keys=[(t,e),(t^1,e),(t,e^1),(t^1,e^1)]
    assert len(set(D[k] for k in keys))==4
    answer={}
    for i,(role,k) in enumerate(zip(roles,keys)):
        assert D[k]==r[role]
        answer[role]=[D[k],'ABCD'[(labels[j]+i)%4],*k]
        if i in [1,2]:
            assert sum(a!=b for a,b in zip(D[k],r['target']))==int(r['bits_different'])>=2
    answers.append(answer)
for arm in arms:
    lines=['In each block find the row at the requested t and id. Copy its four digits followed by a space and its row letter (A, B, C or D). Matching X or Y marks indicate pairs within each block. Return one line per block in order. No commentary.']
    group='same_entity' if arm.startswith('entity') else 'same_tick'
    fmt='({})' if arm.endswith('round') else '[{}]'
    for j,a in enumerate(answers):
        order=['same_entity','target','same_tick']
        if j%2:order.reverse()
        order.insert(0 if j%4>=2 else 3,'diagonal')
        lines.append(f'Block {j+1}')
        for role in order:
            bits,letter,t,e=a[role]
            mark='XY'[int((role in ('target',group))^(j%4 in (0,3)))]
            lines.append(f'{fmt.format(mark)} {letter} t={t:02} id={e:02} {bits}')
        lines.append('Copy t=%02d id=%02d'%tuple(a['target'][2:]))
    (out/(arm+'.txt')).write_text('\n'.join(lines)+'\n')
(out/'private.json').write_text(json.dumps(dict(trial_order=arms,answers=answers,source=digest),indent=2))
