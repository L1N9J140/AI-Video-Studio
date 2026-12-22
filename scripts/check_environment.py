import platform, shutil, subprocess, sys
print(platform.platform(), sys.version)
print('Disk free GB:', round(shutil.disk_usage('.').free/1e9,1))
for cmd in [['nvidia-smi'], ['ffmpeg','-version'], ['git','--version']]:
    if shutil.which(cmd[0]): subprocess.run(cmd, check=False)
    else: print(cmd[0], 'not found')
try:
    import torch
    print('Torch:', torch.__version__, 'CUDA:', torch.cuda.is_available())
except ImportError: print('Torch not installed in this Python')
