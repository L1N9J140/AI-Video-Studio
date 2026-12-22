import os,json
a={}
for drive in ['C:/','D:/']:
 for root,dirs,files in os.walk(drive):
  for f in files:
   try:
    path=os.path.join(root,f)
    if f.lower().endswith(('.safetensors','.gguf','.pt','.pth','.ckpt','.onnx','.bin','.partial')) or len(f)==64:
     size=os.path.getsize(path)
     if size>5000000 or 'CosyVoice2-0.5B' in path:a[path]=size
   except OSError:pass
json.dump(a,open('../disk.json','w'))

