# 本机状态 · 2026-12-23

[可视化入口](workflows/visual/) 含 19 个前端工作流。通过本机 ComfyUI 前端载入 JSON 并将 graphToPrompt 输出提交本机服务。全部完成一次或多次，测试素材和权重留在本机。基础服务 8188，配音节点 8199 独立 CPU 测试。配音节点已装入桌面版 custom_nodes，桌面版下次重新启动后可见。

- H3 基础四项、参考图 4 步加速、五个已有预设和高清长片均已解码验证。[高清批测](workflows/5070ti/hd10.csv) 连续 4 次成功。
- Wan 5B 两项均为 640×352、33 帧。LTX-2 FP8 为 640×352、33 帧，音轨约 1.33 秒。
- RIFE 4.26 从 22 帧 24 fps 得到 43 帧 48 fps，末尾差约半个原始帧。RealESRGAN x2plus 从 576×320 得到 1152×640，22 帧。
- CosyVoice 2 生成 2.88 秒配音。独立环境补齐 rich、gdown、pyarrow、pyworld，主环境用 wave 读取。ACE-Step 1.5 生成 15 秒 FLAC。
- 两盘扫描后新增 20 个文件共 64080841843 字节，保存在 D 盘。没有调用付费 API。核验方式见可视化目录说明。
- 已有 Windows 11、Core Ultra 7 270K Plus、31.5 GiB RAM、RTX 5070 Ti 16303 MiB、驱动 621.40。ComfyUI 0.47.0、模板 0.11.123、Python 3.13.12、Torch 2.12.1+cu130。原先单盘扫描遗漏 C 盘共享模型，已纠正。
