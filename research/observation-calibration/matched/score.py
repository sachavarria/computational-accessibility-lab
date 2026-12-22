import json,re,csv,sys
from pathlib import Path
key=json.loads(Path('prompts/private.json').read_text())
runs=json.loads(Path(sys.argv[1]).read_text())
scores={}
rows=[]
bad=[]
for arm in key['trial_order']:
    reply=runs[arm]
    lines=(reply['text'] or '').strip().splitlines()
    if reply['stop']!='stop' or len(lines)!=8 or not all(re.fullmatch('[01]{4} [ABCD]',l) for l in lines):
        bad.append(arm)
        continue
    scores[arm]=[]
    for j,(line,choices) in enumerate(zip(lines,key['answers']),1):
        bits,letter=line.split()
        match=next((r for r,v in choices.items() if v[0]==bits),'other')
        label=next(r for r,v in choices.items() if v[1]==letter)
        joint=match if label==match else 'discordant'
        flips=sum(a!=b for a,b in zip(bits,choices['target'][0]))
        rows.append([arm,j,*choices['target'][:2],bits,letter,match,label,joint,flips])
        scores[arm].append(joint)
with open('traces.csv','w') as f:
    w=csv.writer(f)
    w.writerow('arm block truth key bits letter bits_match letter_match joint distance'.split())
    w.writerows(rows)
if bad:sys.exit('Inconclusive. Invalid response in '+str(bad))
def S(a):
    return (scores[a].count('same_entity')-scores[a].count('same_tick'))/8
for name,v in scores.items():print(name,v,S(name))
a,b,c,d=map(S,['entity_round','tick_round','entity_square','tick_square'])
print('Criterion met:',a>0>b and c>0>d and min(a-b,c-d)>max(abs(a-c),abs(b-d)))
for i in range(6,9):print(['digits','letters','joint'][i-6],sum(row[i]=='target' for row in rows),'of',len(rows))
