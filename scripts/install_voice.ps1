$ErrorActionPreference='Stop'
$base='D:/ComfyUI'
$env:UV_CACHE_DIR="$base/.studio-cache"
$env:UV_PYTHON_INSTALL_DIR="$base/studio-python"
$env:UV_HTTP_TIMEOUT='300'
$uv="$base/standalone-env/uv.exe"
$voice="$base/studio-voice"
if(!(Test-Path "$voice/Scripts/python.exe")){
    & $uv venv $voice --python 3.11
    if($LASTEXITCODE){throw 'venv creation failed'}
}
if(!(Test-Path "$voice/CosyVoice")){
    git clone --filter=blob:none https://github.com/FunAudioLLM/CosyVoice.git "$voice/CosyVoice"
    if($LASTEXITCODE){throw 'CosyVoice clone failed'}
    git -C "$voice/CosyVoice" checkout 06becc8476ae40d1cb9afe8143e7311e650a301c
    if($LASTEXITCODE){throw 'CosyVoice checkout failed'}
    git -C "$voice/CosyVoice" submodule update --init --recursive
    if($LASTEXITCODE){throw 'Matcha-TTS installation failed'}
}
& $uv pip install --python "$voice/Scripts/python.exe" -r "$PSScriptRoot/voice-requirements.txt"
if($LASTEXITCODE){throw 'Voice dependencies failed'}
$target="$base/ComfyUI/custom_nodes/studio_voice"
if(!(Test-Path $target)){Copy-Item "$PSScriptRoot/../custom_nodes/studio_voice" $target -Recurse}
