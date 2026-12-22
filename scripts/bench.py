import json,time,sys,subprocess,urllib.request as u,pathlib,psutil,av
P=pathlib.Path
def api(path,data=None):
    return json.load(u.urlopen(u.Request('http://127.0.0.1:8188/'+path,json.dumps(data).encode() if data else None,{'Content-Type':'application/json'}),timeout=60))
for case in sys.argv[1:]:
    mode,w,h,n,seed=case.split(':')
    w,h,n,seed=map(int,(w,h,n,seed))
    source='workflows/5070ti/hd10.api.json' if mode=='hd10' else 'workflows/'+mode+'.api.json'
    g=json.loads(P(source).read_bytes())
    g['136' if mode=='reference' else '131']['inputs'].update(width=w,height=h,length=n)
    g['129']['inputs']['noise_seed']=seed
    name=f'{mode}-{w}-{h}-{n}-{seed}'
    g['92']['inputs']['filename_prefix']='studio/bench/'+name
    if any(api('queue').get(k) for k in ('queue_pending','queue_running')):sys.exit('Queue busy')
    if mode=='hd10':
        g['92']['inputs']['filename_prefix']='studio/bench/t2v-'+name[5:]
    pid=api('prompt',{'prompt':g})['prompt_id']
    print(name,pid,flush=True)
    samples=[]
    while not (r:=api('history/'+pid).get(pid)):
        raw=subprocess.check_output(['nvidia-smi','--query-gpu=memory.used,temperature.gpu,utilization.gpu','--format=csv,noheader,nounits']).decode().splitlines()[0]
        samples.append([*map(float,raw.split(',')),round(psutil.virtual_memory().available/2**30,2)])
        if float(raw.split(',')[1])>=82:
            if any(item[1]==pid for item in api('queue')['queue_running']):
                api('interrupt',{'prompt_id':pid})
            sys.exit('Stopped at conservative 82 C core temperature threshold')
        time.sleep(1)
    if not samples:sys.exit('Cached result, change seed')
    m=r['status']['messages']
    if r['status']['status_str']!='success':sys.exit(str(m[-1])[:900])
    f=r['outputs']['92']['images'][0]
    path=P('D:/ComfyUI/Shared/output')/f['subfolder']/f['filename']
    with av.open(str(path)) as v:
        frames=0
        for frame in v.decode(video=0):
            assert (frame.width,frame.height)==(w,h)
            frames+=1
        assert frames==n and v.streams.video[0].average_rate==24
    with av.open(str(path)) as v:assert abs(sum(x.samples for x in v.decode(audio=0))/v.streams.audio[0].rate-n/24)<0.25
    mem,temp,util,ram=zip(*samples)
    row=[name,round((m[-1][1]['timestamp']-m[0][1]['timestamp'])/1000,2),max(mem),max(temp),max(util),min(ram)]
    print(row,flush=True)
    with open('../results.csv','a') as out:print(*row,sep=',',file=out)
    P('../'+name+'.json').write_text(json.dumps(g,indent=2))
    if psutil.virtual_memory().available<0.75*2**30:sys.exit('Resource limit')



