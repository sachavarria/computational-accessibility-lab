"""Post hoc sensitivity analysis. Only strip ASCII spaces before newlines."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
replies=json.loads(Path('responses.json').read_text())
for name,row in replies.items():
    clean,n=re.subn(r' +(?=\n)','',row['text'])
    assert n==7 and clean.replace('\n','  \n')==row['text']
    row['text']=clean
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'normalized.json'
    path.write_text(json.dumps(replies))
    for name in ['score.py','prompts/private.json']:
        dest=Path(tmp)/name
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(Path(name).read_bytes())
    subprocess.run([sys.executable,'score.py',path.name],cwd=tmp,check=True)
    Path('posthoc.csv').write_bytes((Path(tmp)/'traces.csv').read_bytes())
