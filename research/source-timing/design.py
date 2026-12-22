from pathlib import Path
import re,random,json
blocks=Path('evidence.txt').read_text().split('Block ')[1:]
assert len(blocks)==8
follow='Which row is the source of your four digits? Return only its letter (A, B, C or D).'
tasks=[]
for i,block in enumerate(blocks,1):
    number,*rows,query=block.splitlines()
    assert number==str(i) and len(rows)==4
    prefix='Matching X or Y marks indicate pairs.\n'+'\n'.join(rows)+'\n'+query+'. Return the four digits'
    for arm,end in [('joint',' followed by a space and the source row letter (A, B, C or D).'),('delayed','.')]:
        tasks.append(dict(block=i,arm=arm,prompt=prefix+end+' No commentary.'))
random.Random(2212).shuffle(tasks)
Path('design.json').write_text(json.dumps(dict(tasks=tasks,follow=follow),indent=2))
