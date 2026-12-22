param($Root='D:\ComfyUI',$Port=8188)
$ErrorActionPreference='Stop'
try {$stats=Invoke-RestMethod "http://127.0.0.1:$Port/system_stats" -TimeoutSec 3} catch {$stats=$null}
if($stats.system){Write-Output "ComfyUI $($stats.system.comfyui_version) active on $Port"; return}
$app=Join-Path $Root ComfyUI
$configs=@(Get-ChildItem "$env:APPDATA/Comfy Desktop/instance-model-paths/*.yaml" | Where-Object {Select-String -Path $_.FullName -SimpleMatch "$Root\Shared\models" -Quiet})
if($configs.Count -ne 1){throw 'Start the desired instance in Comfy Desktop first'}
& "$app/.venv/Scripts/python.exe" "$app/main.py" --listen 127.0.0.1 --port $Port --disable-all-custom-nodes --disable-api-nodes --extra-model-paths-config $configs[0].FullName --input-directory "$Root/Shared/input" --output-directory "$Root/Shared/output"
