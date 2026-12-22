# 工作流与资源

API JSON 用 scripts/run.py 提交，默认 8188。check 为无模型编码测试。其余四个由本机 [官方模板](https://github.com/Comfy-Org/workflow_templates) video_minimax_h3_t2v、i2v、r2v 的节点和连接简化而来，固定时长和分辨率，前三项 Turbo，参考图普通模式，四项均已完成短片推理。首尾帧使用同一 MiniMaxH3ImageToVideo 的 first_frame 和 last_frame。图片由 fixtures.py 创建并上传到本地，也可将 LoadImage 的 image 改成自己上传的文件名。

| 文件前缀 | 输入 | 主模型 |
|---|---|---|
| t2v | 文本 | FL2VA |
| i2v | 文本和首图 | FL2VA |
| first-last | 文本和两帧 | FL2VA |
| reference | 文本和参考图 | REF2VA |

音频文件 audio_ace_step_1_5_checkpoint.json 是原版 UI 模板，需 ace_step_1.5_turbo_aio.safetensors。已下载，15 秒器乐版见 [可视化目录](visual/)。模型来源见 [清单](../models/registry.json)。H3 受 [社区协议](https://huggingface.co/Comfy-Org/MiniMax-H3) 约束，另核对 [Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo) 条款。

## 备选组件

- [Wan2.2](https://github.com/Wan-Video/Wan2.2) 的 video_wan2_2_5B_ti2v 共用文生和图生入口，优先作为显存对照组。
- [LTX-2](https://github.com/Lightricks/LTX-2) 支持音视频联合生成，备选 video_ltx2_3_t2v。已另行测试 Wan 5B 与 LTX-2 distilled FP8。
- [Comfy Skills](https://github.com/Comfy-Org/comfy-skills) 供 SDK 与工作流开发参考，云端部分未启用。[VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) 可扩展视频读写，当前使用原生节点。
- [CosyVoice](https://github.com/FunAudioLLM/CosyVoice)、[RIFE 节点](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation)、[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) 已有对应可视化工作流，RIFE 使用内置节点。现有脚本使用系统语音、FFmpeg 合成音、运动补偿插帧与 Lanczos 放大锐化。


