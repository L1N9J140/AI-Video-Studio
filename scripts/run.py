import json,sys,time,urllib.request as u
def call(path,data=None):
    try:
        return json.load(u.urlopen(u.Request("http://127.0.0.1:8188/"+path,data,{"Content-Type":"application/json"}),timeout=30))
    except u.HTTPError as e:
        sys.exit(e.read().decode()[:1500])
pid=call("prompt",json.dumps({"prompt":json.load(open(sys.argv[1],encoding="utf-8-sig"))}).encode())["prompt_id"]
print(pid,flush=True)
for _ in range(7200):
    h=call("history/"+pid).get(pid)
    if h:
        print(h["outputs"])
        if h["status"]["status_str"]!="success":sys.exit(str(h["status"])[:1200])
        break
    time.sleep(1)
else:sys.exit("Timeout")

