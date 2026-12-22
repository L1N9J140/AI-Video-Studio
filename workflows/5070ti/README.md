## RTX 5070 Ti 16 GB 文生视频实测

[逐次记录](results.csv) 共 11 次。ComfyUI 0.47.0 运行中，缓存可能缩短耗时。H3 FL2VA INT8，Qwen3VL NVFP4，Turbo LoRA 1.0，8 步，res_multistep/simple，24 fps。仅调尺寸、帧数及种子。所有文件完成逐帧解码、尺寸和帧率检查并有可解码音频。采样约每秒一次，整卡占用含其他进程。未验证长时间批量生产。

|预设|尺寸|帧数|时长|生成秒数|
|---|---|---:|---:|---:|
|balanced|832×480|124|5.17|61.15 / 55.76 / 55.43|
|detail|1024×576|124|5.17|103.13|
|high|1280×736|124|5.17|216.84|
|long|832×480|175|7.29|97.55|
|extended|832×480|243|10.13|161.40|

默认建议 balanced，种子 52、53、54 连续通过，保存 52。其他档各测一次。high 比 detail 耗时增加约 110%，最低可用 RAM 仅 0.79 GiB，建议单独运行。最高分辨率和最长时长分别测试，不能据此推断两者能组合。其余输入模式沿用原短片预设。

从仓库根目录运行。改节点 131 的 prompt 和 129 的 noise_seed 可换内容并避免整图缓存。bench 参数顺序为模式、宽、高、帧数、种子。脚本默认 8188 和 D 盘共享输出，记录保存在仓库上一级。

~~~powershell
$p='D:/ComfyUI/ComfyUI/.venv/Scripts/python.exe'
& $p scripts/run.py workflows/5070ti/balanced.api.json
& $p scripts/bench.py t2v:832:480:124:55
~~~
