param([string]$Video,[string]$Text='Local video production test.',[string]$Destination='output')
$ErrorActionPreference='Stop'
$ff=(Get-ChildItem "$PSScriptRoot/../../media/imageio_ffmpeg/binaries/ffmpeg*.exe" | Select-Object -First 1).FullName
function Invoke-Media { & $ff -hide_banner -loglevel error -n @args
if ($LASTEXITCODE) {throw "FFmpeg failed $LASTEXITCODE"} }
$dir=(New-Item -Force -ItemType Directory $Destination).FullName
$voice=New-Object -ComObject SAPI.SpVoice
$wave=New-Object -ComObject SAPI.SpFileStream
if(Test-Path "$dir/voice.wav"){throw 'Choose a fresh output directory'}
$wave.Open("$dir/voice.wav",3,$false)
try {$voice.AudioOutputStream=$wave; $null=$voice.Speak($Text)} finally {$wave.Close()}
Invoke-Media -f lavfi -i 'aevalsrc=0.04*(sin(2*PI*220*t)+sin(2*PI*330*t)+sin(2*PI*440*t))*(0.6+0.4*cos(2*PI*t)):s=44100:d=8' -af 'afade=t=out:st=7:d=1' "$dir/music.wav"
Invoke-Media -i "$dir/voice.wav" -i "$dir/music.wav" -filter_complex '[0:a][1:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.9' "$dir/mix.wav"
Invoke-Media -i $Video -vf 'minterpolate=fps=24:mi_mode=mci' -an "$dir/interpolated.mp4"
Invoke-Media -i "$dir/interpolated.mp4" -vf 'scale=iw*2:ih*2:flags=lanczos,unsharp=5:5:0.4' -an "$dir/enhanced.mp4"
