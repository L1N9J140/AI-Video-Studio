# 可视化工作流

在 ComfyUI 的画布空白处拖入本目录的单个 JSON，检查输入后点运行。主实例为 http://127.0.0.1:8188 。下载新模型后若旧页面显示空选项，请刷新页面。每次改种子可避免命中前一次的采样缓存。上级目录的 *.api.json 供脚本使用。

|文件|用途与输入|
|---|---|
|check|无权重测试，12 帧色块|
|t2v|H3 文生短视频，修改 prompt|
|i2v、first-last|H3 图生与首尾帧，分别选择一张和两张图|
|reference、ref-turbo|H3 参考图，普通 20 步、加速 4 步|
|balanced、detail、high|H3 约 5 秒，分别为 832×480、1024×576、1280×736|
|long、extended|H3 832×480，约 7 秒、10 秒|
|hd10|H3 1280×736，243 帧，24 fps，8 步；显存压力大，请单任务执行|
|wan、wan-i2v|Wan 2.2 5B 文生、图生，640×352，33 帧，无音轨|
|ltx|LTX-2 19B distilled FP8 单阶段音视频，640×352，33 帧|
|music|ACE-Step 1.5，15 秒器乐示例，FLAC 输出|
|voice|CosyVoice 2 中文配音，本机测试实例 http://127.0.0.1:8199 ，使用官方仓库内置示例音色。桌面版下次重新启动时加载新节点。每段最多 400 字符|
|rife|RIFE 4.26 两倍补帧，默认 24→48 fps。换片后将 CreateVideo 帧率设为输入帧率两倍，末尾可能少一个输出帧|
|upscale|RealESRGAN x2plus 逐帧超分，沿用原帧率。先用短片试跑，整段解码会占用内存|

本机 Shared/input 已放入 studio-first.png、studio-last.png、studio-test.mp4。迁移至其他电脑可直接替换 LoadImage 和 LoadVideo 的输入。配音与音乐独立输出，未自动合成至视频。生成视频使用蓝球或海岸等通用测试提示词。API 和可视化文件由本机官方模板及实际注册节点生成，模型见 [安装脚本](../../scripts/fetch_extra.py)。

## 复现

本机已安装，无需重下。新环境按仓库 README 配置 Desktop，脚本假定 D:/ComfyUI 布局。下载前请检查磁盘和模型许可。下面的全盘文件名清单保留在仓库外，包含本机路径，请勿提交。额外模型空目录下载量约 64.08 GB，另需基础 H3 及 Wan 用的 umt5_xxl_fp8_e4m3fn_scaled.safetensors。检测到同名同大小文件但不在已配置目录时，需将所在目录加入 Desktop 模型路径。配音需要独立的目录结构。

~~~powershell
$p='D:/ComfyUI/ComfyUI/.venv/Scripts/python.exe'
& $p scripts/scan_models.py
& $p scripts/fetch_extra.py ../disk.json
./scripts/install_voice.ps1
./scripts/start_voice.ps1
~~~

官方来源包括 [CosyVoice](https://github.com/FunAudioLLM/CosyVoice)、[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)、[RIFE](https://huggingface.co/Comfy-Org/frame_interpolation)、[LTX-2](https://huggingface.co/Lightricks/LTX-2)、[ACE-Step](https://huggingface.co/Comfy-Org/ace_step_1.5_ComfyUI_files)、[Wan](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged)。下载脚本按 Hugging Face LFS 的 SHA-256 校验新文件，无 LFS 哈希时按大小校验，GitHub Release 文件按大小校验。
