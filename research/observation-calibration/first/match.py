"""Design audit, independent of model replies. Uses public CAL-002 only."""
import csv,sys,itertools,hashlib,json
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()==json.loads(Path('prompts/private.json').read_text())['sha256']
with src.open() as f:
    data={(int(r['t']),int(r['id'])):''.join(r[k] for k in ['received','signal','memory','effect']) for r in csv.DictReader(f)}
def dist(a,b):return sum(x!=y for x,y in zip(a,b))
def eligible():
    for t,e in itertools.product(range(0,24,2),range(0,8,2)):
        keys=list(itertools.product([t,t+1],[e,e+1]))
        v=[data[k] for k in keys]
        if len(set(v))!=4:continue
        options=[]
        for i,(time,entity) in enumerate(keys):
            if dist(v[i],v[i^1])==dist(v[i],v[i^2])>=2:
                options.append((time,entity,v[i],v[i^2],v[i^1],v[i^3],dist(v[i],v[i^1])))
        yield options
blocks=list(eligible())
print('Distinct-value blocks:',len(blocks),'of 48')
print('Blocks with an equally distant pair, both at least two bits away:',sum(map(bool,blocks)))
def select(i,rows,used):
    if len(rows)==8:return rows
    if len(blocks)-i<8-len(rows):return
    for r in blocks[i]:
        if r[2] not in used:
            result=select(i+1,rows+[r],used|{r[2]})
            if result:return result
    return select(i+1,rows,used)
rows=select(0,[],set())
assert rows
with open('possible-future-probes.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['t','id','target','same_entity','same_tick','diagonal','bits_different'])
    w.writerows(rows)
