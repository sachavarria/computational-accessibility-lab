import csv,json,sys,re
from pathlib import Path
def parse(path):
    d=json.loads(Path(path).read_text())
    assert len(d)==4
    result={}
    for arm,r in d.items():
        lines=[x.rstrip(' ') for x in r['text'].splitlines()]
        if r['stop']!='stop' or len(lines)!=8 or not all(re.fullmatch('[01]{4} [ABCD]',x) for x in lines):
            sys.exit('inconclusive: '+arm)
        for j,x in enumerate(lines,1):result[arm,j]=x
    return result
key=json.loads(Path('prompts/private.json').read_text())
pre,post=map(parse,sys.argv[1:3])
primary=[('entity_round',2),('entity_round',6),('entity_square',2)]
with open('changes.csv','w') as f:
    w=csv.writer(f)
    w.writerow('arm block selected prior_output new_output digits_changed row_changed joint_after'.split())
    for (arm,j),value in pre.items():
        a=key['answers'][j-1]
        bits,letter=post[arm,j].split()
        joint=next((k for k,v in a.items() if v[:2]==[bits,letter]),'discordant')
        selected=(arm,j) in primary
        row=[arm,j,selected,value,post[arm,j],bits!=value[:4],letter!=value[-1].translate(str.maketrans('AB','BA')),joint]
        if selected:
            assert value==a['same_entity'][0]+' A' and a['same_entity'][1]=='B' and a['same_tick'][1]=='A'
            print(row)
        w.writerow(row)
