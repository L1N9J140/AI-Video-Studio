# 2026-12-22 本机部署

- Windows 11 build 26300，Core Ultra 7 270K Plus，RAM 31.5 GiB，RTX 5070 Ti 16303 MiB，驱动 621.40。起始显存已占约 12 GiB。C/D 可用约 569/412 GB。
- 复用 D:/ComfyUI，ComfyUI 0.47.0，模板 0.11.123，Python 3.13.12，Torch 2.12.1+cu130，CUDA 可用。Git 2.56.0。独立实例 8199 注册 H3 节点，资产数据库被另一实例占用，未启用资产索引。
- 已有 REF2VA INT8 和 Union 补丁，文件大小与官方一致。获批补齐约 44 GB，含 FL2VA INT8、Qwen3VL NVFP4、双 VAE 和两份 Turbo LoRA。正在下载，SHA-256 以安装日志为准。没有使用付费 API。
- check.api.json 成功输出 320×192、12 fps、12 帧 H.264。SAPI 配音、8 秒合成和弦及混音可解码。FFmpeg 运动补偿 24 fps、放大至 640×384，各解码 21 帧，末端有帧损失。纯色输入无法评估运动质量。使用 PowerShell 7，旧版 Windows PowerShell 拦截脚本。
- H3 四项首次请求均因缺失模型未通过 /prompt 校验。预设 576×320、22 帧、24 fps、seed 42、res_multistep/simple，FL2VA 8 步、REF2VA 4 步。待完成权重校验和 GPU 推理。未验证 16 GB 显存能否跑通。
