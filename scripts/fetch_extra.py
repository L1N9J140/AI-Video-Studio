import json,sys,pathlib,hashlib,subprocess,concurrent.futures
P=pathlib.Path
root=P('D:/ComfyUI/Shared/models')
inventory=json.load(open(sys.argv[1]))
def curl(*args):
    return subprocess.check_output(['curl.exe','-fsSL','--retry','5','--connect-timeout','30','--speed-limit','4096','--speed-time','90',*args])
def install(job):
    repo,key,target=job
    if repo=='github':
        url='https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/'+key
        size=next(x['size'] for x in json.loads(curl('https://api.github.com/repos/xinntao/Real-ESRGAN/releases/tags/v0.2.1'))['assets'] if x['name']==key)
        sha=None
    else:
        meta=json.loads(curl('https://huggingface.co/api/models/'+repo+'?blobs=true'))
        info=next(x for x in meta['siblings'] if x['rfilename']==key)
        size=info['size'];sha=info.get('lfs',{}).get('sha256')
        url='https://huggingface.co/'+repo+'/resolve/'+meta['sha']+'/'+key
    dst=root/target/P(key).name
    dst.parent.mkdir(exist_ok=True,parents=True)
    tmp=dst.with_suffix(dst.suffix+'.partial')
    for path in [dst]+[P(x) for x,s in inventory.items() if s==size and (P(x).name==dst.name or P(x).name==sha)]:
        if path.exists() and path.stat().st_size==size and (repo!='FunAudioLLM/CosyVoice2-0.5B' or path==dst):
            print('Reusing',path,flush=True);return
    if dst.exists():raise ValueError(dst)
    print('Fetch',key,size,flush=True)
    if not tmp.exists() or tmp.stat().st_size<size:curl('-C','-','-o',str(tmp),url)
    with tmp.open('rb') as stream:
        if tmp.stat().st_size!=size or (sha and hashlib.file_digest(stream,'sha256').hexdigest()!=sha):raise ValueError(key)
    tmp.rename(dst)
    print('OK',key,flush=True)
jobs=[
('Comfy-Org/frame_interpolation','frame_interpolation/rife_v4.26.safetensors','frame_interpolation'),
('github','RealESRGAN_x2plus.pth','upscale_models'),
('Comfy-Org/MiniMax-H3','loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors','loras'),
('Comfy-Org/Wan_2.2_ComfyUI_Repackaged','split_files/vae/wan2.2_vae.safetensors','vae'),
('Comfy-Org/ace_step_1.5_ComfyUI_files','checkpoints/ace_step_1.5_turbo_aio.safetensors','checkpoints'),
('Comfy-Org/Wan_2.2_ComfyUI_Repackaged','split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors','diffusion_models'),
('Comfy-Org/ltx-2','split_files/text_encoders/gemma_3_12B_it_fp4_mixed.safetensors','text_encoders'),
('Lightricks/LTX-2','ltx-2-19b-distilled-fp8.safetensors','checkpoints')]
voice_files=['campplus.onnx','cosyvoice2.yaml','flow.pt','hift.pt','llm.pt','speech_tokenizer_v2.onnx',
             *['CosyVoice-BlankEN/'+x for x in ('config.json','generation_config.json','merges.txt','model.safetensors','tokenizer_config.json','vocab.json')]]
jobs.extend(('FunAudioLLM/CosyVoice2-0.5B',x,'audio_encoders/CosyVoice2-0.5B/'+str(P(x).parent)) for x in voice_files)
errors=[]
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    for f in concurrent.futures.as_completed([pool.submit(install,j) for j in jobs]):
        if f.exception():errors.append(f.exception());print('FAILED',f.exception(),flush=True)

if errors:sys.exit(1)
