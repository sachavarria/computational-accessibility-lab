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
        replies={}
        for arm in json.loads(Path('prompts/private.json').read_text())['trial_order']:
            prompt=Path('prompts',arm+'.txt').read_text()
            request=dict(messages=[dict(role='user',content=prompt)],temperature=0,seed=3003,max_tokens=128,cache_prompt=False,chat_template_kwargs={'enable_thinking':False})
            req=urllib.request.Request(base+'/v1/chat/completions',data=json.dumps(request).encode(),headers={'Content-Type':'application/json'})
            raw=opener.open(req,timeout=600).read()
            (out/(arm+'.json')).write_bytes(raw)
            obj=json.loads(raw)
            choice=obj['choices'][0]
            replies[arm]=dict(text=choice['message']['content'],stop=choice['finish_reason'],usage=obj['usage'])
            print(arm,obj['usage'],flush=True)
        (out/'responses.json').write_text(json.dumps(replies,indent=2))
    finally:
        server.terminate()
        server.wait(timeout=30)
