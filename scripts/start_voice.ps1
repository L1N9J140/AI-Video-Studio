$voiceUser=(New-Item -ItemType Directory 'D:/ComfyUI/studio-voice/user' -Force).FullName
& 'D:/ComfyUI/ComfyUI/.venv/Scripts/python.exe' 'D:/ComfyUI/ComfyUI/main.py' --cpu --port 8199 --listen 127.0.0.1 --user-directory $voiceUser --database-url 'sqlite:///:memory:' --disable-all-custom-nodes --whitelist-custom-nodes studio_voice --disable-api-nodes --output-directory D:/ComfyUI/Shared/output
