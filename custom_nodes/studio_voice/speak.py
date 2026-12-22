import sys,os,pathlib
root=pathlib.Path("D:/ComfyUI/studio-voice/CosyVoice")
os.environ.update(CUDA_VISIBLE_DEVICES="",HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1")
sys.path[:0]=[str(root),str(root/"third_party/Matcha-TTS")]
import torch,soundfile
torch.set_num_threads(6)
from cosyvoice.cli.cosyvoice import CosyVoice2
if __name__=="__main__":
    model=CosyVoice2("D:/ComfyUI/Shared/models/audio_encoders/CosyVoice2-0.5B")
    text=sys.stdin.buffer.read().decode("utf8").strip()
    chunks=model.inference_cross_lingual(text,str(root/"asset/cross_lingual_prompt.wav"),stream=False,speed=float(sys.argv[2]),text_frontend=False)
    audio=torch.cat([c["tts_speech"] for c in chunks],dim=1)
    soundfile.write(sys.argv[1],audio.squeeze().cpu().numpy(),model.sample_rate)
