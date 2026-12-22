"""Local, CPU-only CosyVoice2 bridge with an isolated Python environment."""
from pathlib import Path
import subprocess,tempfile
import wave,numpy as np
import torch

class StudioVoice:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{"text":("STRING",{"multiline":True,"default":"欢迎使用本地视频工作室。"}),"speed":("FLOAT",{"default":1.0,"min":0.7,"max":1.4,"step":0.05})}}
    RETURN_TYPES=("AUDIO",)
    FUNCTION="render"
    CATEGORY="audio/studio"

    def render(self,text,speed):
        if not 0<len(text.strip())<=400:
            raise ValueError("Use 1 to 400 characters per clip")
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"voice.wav"
            subprocess.run(["D:/ComfyUI/studio-voice/Scripts/python.exe","-I",str(Path(__file__).with_name("speak.py")),str(out),str(speed)],input=text.encode("utf8"),check=True,timeout=900)
            with wave.open(str(out),'rb') as wav:
                sr=wav.getframerate()
                audio=np.frombuffer(wav.readframes(wav.getnframes()),dtype='<i2').astype('float32').reshape(-1,1)/32768
            return ({"waveform":torch.from_numpy(audio.T.copy()).unsqueeze(0),"sample_rate":sr},)

NODE_CLASS_MAPPINGS={"StudioCosyVoice2":StudioVoice}
NODE_DISPLAY_NAME_MAPPINGS={"StudioCosyVoice2":"CosyVoice 2 · Local narration"}

