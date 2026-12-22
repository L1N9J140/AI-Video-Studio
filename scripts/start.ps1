param($Root='D:\ComfyUI',$Port=8199)
$ErrorActionPreference='Stop'
$app=Join-Path $Root ComfyUI
$models=(Resolve-Path "$Root/Shared/models").Path.Replace('\','/')
$config=New-TemporaryFile
try {
@"
studio:
  base_path: "$models"
  diffusion_models: diffusion_models
  model_patches: model_patches
  vae: vae
  text_encoders: text_encoders
  loras: loras
  checkpoints: checkpoints
  upscale_models: upscale_models
"@ | Set-Content -Encoding utf8 $config
& "$app/.venv/Scripts/python.exe" "$app/main.py" --listen 127.0.0.1 --port $Port --disable-all-custom-nodes --disable-api-nodes --extra-model-paths-config $config.FullName --output-directory "$Root/Shared/output"
} finally { Remove-Item -LiteralPath $config.FullName }
