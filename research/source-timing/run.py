"""Run from this directory. Arguments: llama-server binary, GGUF file."""
import hashlib, json, os, subprocess, sys, time, urllib.request
from pathlib import Path
binary,model=map(lambda s:Path(s).resolve(),sys.argv[1:])
with model.open('rb') as f:
    if hashlib.file_digest(f,'sha256').hexdigest()!='d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785': raise ValueError('Model mismatch')
out=Path('runs')
out.mkdir()
base='http://127.0.0.1:18903'
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
args=[str(binary),'-m',str(model),'-t','4','-tb','4','-c','2048','-np','1','--host','127.0.0.1','--port','18903','--no-webui','--reasoning','off','--cache-ram','0','--no-warmup']
env=dict(os.environ,LD_LIBRARY_PATH=str(binary.parent))
with open('engine.log','w') as log:
    server=subprocess.Popen(args,stdout=log,stderr=log,env=env)
    try:
        for _ in range(120):
            if server.poll() is not None:raise RuntimeError('Server failed to start')
            try:
                if opener.open(base+'/health',timeout=2).status==200:break
            except OSError:time.sleep(1)
        else:raise TimeoutError()
        def call(name,messages,parent=None):
            request=dict(messages=messages,temperature=0,seed=3003,max_tokens=128,cache_prompt=False,chat_template_kwargs={'enable_thinking':False})
            req=urllib.request.Request(base+'/v1/chat/completions',data=json.dumps(request).encode(),headers={'Content-Type':'application/json'})
            record=dict(messages=messages)
            if parent:record['parent']=parent
            try:
                raw=opener.open(req,timeout=300).read()
                (out/(name+'.raw')).write_bytes(raw)
                obj=json.loads(raw)
                choice=obj['choices'][0]
                record.update(text=choice['message']['content'],stop=choice['finish_reason'],usage=obj['usage'])
            except Exception as e:
                record.update(text='',stop='error',error=str(e))
            path=out/(name+'.json')
            with path.open('x') as f:
                json.dump(record,f,indent=2)
                f.flush()
                os.fsync(f.fileno())
            saved=path.read_bytes()
            print(name,record['stop'],flush=True)
            return json.loads(saved),hashlib.sha256(saved).hexdigest()
        design=json.loads(Path('design.json').read_text())
        for task in design['tasks']:
            name=str(task['block'])+'_'+task['arm']
            msgs=[dict(role='user',content=task['prompt'])]
            saved,digest=call(name,msgs)
            if task['arm']=='delayed' and saved['stop']=='stop' and saved['text']:
                call(name+'_source',msgs+[dict(role='assistant',content=saved['text']),dict(role='user',content=design['follow'])],digest)
    finally:
        server.terminate()
        server.wait(timeout=30)
