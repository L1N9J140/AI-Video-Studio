import hashlib, pathlib, subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor
root=pathlib.Path(sys.argv[1])
url="https://huggingface.co/"
repo="Comfy-Org/MiniMax-H3"
def curl(*args):
    return subprocess.check_output(["curl.exe","-fsSL","--retry","3","--connect-timeout","20","--speed-limit","1024","--speed-time","60",*args])
meta=json.loads(curl(url+"api/models/"+repo+"?blobs=true"))
files={x["rfilename"]:x for x in meta["siblings"]}
def install(key):
    f=files[key]
    dst=root/key
    dst.parent.mkdir(exist_ok=True,parents=True)
    tmp=dst.with_suffix(".partial")
    if not dst.exists() and (not tmp.exists() or tmp.stat().st_size<f["size"]):
        print("Downloading",key,flush=True)
        curl("-C","-","-o",str(tmp),url+repo+"/resolve/"+meta["sha"]+"/"+key)
    src=dst if dst.exists() else tmp
    with src.open("rb") as stream:
        if src.stat().st_size!=f["size"] or hashlib.file_digest(stream,"sha256").hexdigest()!=f["lfs"]["sha256"]:
            raise ValueError(str(src))
    if src==tmp: tmp.rename(dst)
    print("Verified",key,flush=True)
keys="""text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq
diffusion_models/minimax_h3_fl2va_pruned_int8_convrot
vae/minimax_h3_audio_vae_fp32
vae/minimax_h3_video_vae_int8_convrot
loras/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16
loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16
diffusion_models/minimax_h3_ref2va_pruned_int8_convrot
model_patches/minimax_h3_fun_controlnet_union_pruned_int8_convrot""".split()
with ThreadPoolExecutor(3) as pool:
    list(pool.map(install,[k+".safetensors" for k in keys]))
