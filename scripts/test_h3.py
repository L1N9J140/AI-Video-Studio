import pathlib, sys, subprocess, time, hashlib,json,urllib.request
from model_paths import locate
jobs=['t2v','i2v','first-last','reference']
meta=json.load(urllib.request.urlopen('https://huggingface.co/api/models/Comfy-Org/MiniMax-H3?blobs=true',timeout=60))
index={pathlib.Path(f['rfilename']).name:f for f in meta['siblings']}
files=set()
for job in jobs:
    for node in json.loads(pathlib.Path(f'workflows/{job}.api.json').read_bytes()).values():
        files.update(v for v in node['inputs'].values() if isinstance(v,str) and v.endswith('.safetensors'))
for attempt in range(2160):
    if all(locate(index[f]['rfilename']).exists() for f in files): break
    time.sleep(30)
else: sys.exit('Missing weights after 18 hours')
for name in sorted(files):
    entry=index[name]
    with locate(entry['rfilename']).open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=entry['lfs']['sha256']: sys.exit('Checksum failed '+name)
    print('Verified',name,flush=True)
for job in jobs:
    print(time.ctime(),job,flush=True)
    result=subprocess.run([sys.executable,'scripts/run.py',f'workflows/{job}.api.json'])
    if result.returncode: sys.exit('Stopped on '+job)

