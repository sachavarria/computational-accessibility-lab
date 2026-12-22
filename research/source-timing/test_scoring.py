"""Synthetic scorer tests. Never modifies experimental replies."""
import hashlib,csv,json,tempfile,subprocess,sys
from pathlib import Path
design=json.loads(Path('design.json').read_text())
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    (folder/'design.json').write_text(json.dumps(design))
    runs=folder/'runs'
    runs.mkdir()
    def write(name,messages,text,**kwargs):
        payload=json.dumps(dict(messages=messages,text=text,stop='stop',**kwargs)).encode()
        (runs/(name+'.json')).write_bytes(payload)
        return hashlib.sha256(payload).hexdigest()
    for t in design['tasks']:
        arm=t['arm']
        name=str(t['block'])+'_'+arm
        msgs=[dict(role='user',content=t['prompt'])]
        rows=t['prompt'].splitlines()[1:5]
        coord=t['prompt'].split('Copy ')[1].split('.')[0]
        target=next(r for r in rows if coord in r)
        foil=next(r for r in rows if coord not in r)
        correct,wrong=[r.split()[-1] for r in [target,foil]]
        good,bad=[r.split()[1] for r in [target,foil]]
        if arm=='joint':write(name,msgs,correct+'  '+good+'  \n')
        else:
            digits=wrong if t['block']<3 else correct
            label={1:bad,2:good,3:bad,4:'not a letter'}.get(t['block'],good)
            sha=write(name,msgs,digits)
            write(name+'_source',msgs+[dict(role='assistant',content=digits),dict(role='user',content=design['follow'])],label,parent=sha)
    subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=tmp,check=True,stdout=subprocess.DEVNULL)
    with (folder/'items.csv').open() as f:items=list(csv.DictReader(f))
    assert all(r['correct']==r['support']=='True' for r in items if r['arm']=='joint')
    assert [(r['correct'],r['support'],r['target_named']) for r in items if r['arm']=='delayed'][:4]==[
        ('False','True','False'),('False','False','True'),('True','False','False'),('True','','')]
    print('Synthetic tests passed for supported errors, unsupported errors, wrong citations, whitespace and invalid follow-ups.')
