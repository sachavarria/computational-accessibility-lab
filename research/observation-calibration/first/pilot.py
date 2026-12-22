"""Offline CAL-003 diagnostic. No model calls. Python 3.10+."""
import csv, hashlib, itertools, json, random, sys
from pathlib import Path

arms = ('entity_round','tick_round','entity_square','tick_square')
fields = ['received','signal','memory','effect']

def build(path, out, calibration):
    data = {}
    with path.open(encoding='utf-8-sig', newline='') as fp:
        for row in csv.DictReader(fp):
            key = int(row['t']), int(row['id'])
            value = ''.join(row[f] for f in fields)
            if key in data or len(value)!=4 or any(row[f] not in ('0','1') for f in fields):
                raise ValueError('Duplicate coordinate or malformed binary record')
            data[key] = value
    if calibration:
        data = {k:v for k,v in data.items() if k[0]<24 and k[1]<8}
    if len(data)!=192:
        raise ValueError('Expected 192 records. Check the CAL-003 schema before adapting.')
    times, ids = (sorted(set(k[i] for k in data)) for i in (0,1))
    if set(data)!=set(itertools.product(times,ids)) or (len(times),len(ids))!=(24,8):
        raise ValueError('Expected a 24 by 8 rectangle. Do not infer missing cells.')
    # One non-overlapping block per pair of ticks and pair of entities.
    blocks = []
    for t in range(0,24,2):
        for e in range(0,8,2):
            block = list(itertools.product(times[t:t+2], ids[e:e+2]))
            if len(set(data[k] for k in block))==4:
                blocks.append(block)
    if len(blocks)<2:
        raise ValueError('Insufficient unambiguous blocks. Stop before running.')
    out.mkdir(exist_ok=False)
    rng=random.Random(3003)
    rng.shuffle(blocks)
    n=min(len(blocks)//2*2,8)
    blocks=blocks[:n]
    probes=[]
    # Both possible foils are ONE line from the target. Alternate orientation.
    for j,block in enumerate(blocks):
        target=block[j%4]
        entity=next(k for k in block if k[1]==target[1] and k!=target)
        tick=next(k for k in block if k[0]==target[0] and k!=target)
        other=next(k for k in block if k not in [target,entity,tick])
        order=[entity,target,tick,other] if j%2==0 else [tick,target,entity,other]
        if j%4>=2:order=[order[-1]]+order[:-1]
        probes.append((order,target))
    answer=[]
    for block,target in probes:
        answer.append({('correct' if k==target else 'same_entity' if k[1]==target[1]
                        else 'same_tick' if k[0]==target[0] else 'diagonal'):data[k] for k in block})
    for arm in arms:
        axis=1 if arm.startswith('entity') else 0
        fmt='({})' if arm.endswith('round') else '[{}]'
        lines=['For each numbered block, copy the four digits at the requested t and id.',
               'Matching letters mark pairs within a block. Return one four-digit string per block, in order, one per line. No commentary.']
        for j,(block,target) in enumerate(probes):
            lines.append(f'Block {j+1}')
            for k in block:
                tag='X' if k[axis]==target[axis] else 'Y'
                if j%4 in (1,2):tag={'X':'Y','Y':'X'}[tag]
                lines.append(f'{fmt.format(tag)} t={k[0]:02} id={k[1]:02} {data[k]}')
            lines.append(f'Copy t={target[0]:02} id={target[1]:02}')
        (out/(arm+'.txt')).write_text('\n'.join(lines)+'\n')
    order=list(arms)
    rng.shuffle(order)
    key=dict(calibration=calibration,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
             trial_order=order,answers=answer)
    (out/'private.json').write_text(json.dumps(key,indent=2))
    print('CAL-002 calibration only' if calibration else 'Confirm source identity before use',n,'probes',order)

def score(path, responses):
    key=json.loads((path/'private.json').read_text())
    answers=key['answers']
    scores={}
    for arm in arms:
        record=responses[arm]
        rows=record['text'].strip().splitlines()
        if record['stop']!='stop' or len(rows)!=len(answers) or any(len(s)!=4 or set(s)-set('01') for s in rows):
            raise ValueError(f'{arm}: retain failure and mark comparison inconclusive')
        labels=[next((k for k,v in a.items() if v==s),'other') for a,s in zip(answers,rows)]
        scores[arm]=(labels.count('same_entity')-labels.count('same_tick'))/len(answers)
        print(arm,labels,scores[arm])
    a,b,c,d=[scores[k] for k in arms]
    print('grouping contrasts',a-b,c-d,'style changes',a-c,b-d)
    return a>0>b and c>0>d and min(a-b,c-d)>max(abs(a-c),abs(b-d))

if __name__=='__main__':
    if sys.argv[1]=='score':
        print('Directional criterion met:',score(Path(sys.argv[2]),json.loads(Path(sys.argv[3]).read_text())))
    else:
        if sys.argv[1] not in ('build','calibrate'):raise ValueError('Use build, calibrate or score')
        build(Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[1]=='calibrate')
