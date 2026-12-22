# AI Video Studio

通用本地视频平台，当前复用 Windows ComfyUI Desktop 目录布局。详见 [测试记录](PROJECT_STATUS.md) 和 [工作流](workflows/README.md)。

## Windows / PowerShell 7

首次安装可从 [ComfyUI 官方](https://www.comfy.org/download) 获取 Desktop。以下命令按本机路径编写，其他机器按实际环境修改。使用仓库根目录。

```powershell
$p='D:/ComfyUI/ComfyUI/.venv/Scripts/python.exe'
& $p scripts/check_environment.py
./scripts/start.ps1
```

独立服务仅监听 127.0.0.1:8199，关闭自定义节点和 API 节点。另开终端，重新设置 $p 后执行以下命令。若本机已有服务及测试图，请跳过启动和 fixtures。

```powershell
& $p scripts/run.py workflows/check.api.json
& $p scripts/fixtures.py
```

仅在确认模型许可及下载预算后运行下列安装命令。空目录约 67 GB，本机补齐约 44 GB。需要 curl.exe 和 Python 3.11+，下载中断可重跑，校验失败需先检查对应文件。test_h3 最多等待文件 18 小时，校验通过才按顺序执行四项测试，失败即停。

```powershell
& $p scripts/install_h3.py D:/ComfyUI/Shared/models
& $p scripts/test_h3.py D:/ComfyUI/Shared/models
```

独立后处理示例，默认使用 Windows SAPI，声音语言取决于系统。视频输出为静音，配音和伴奏单独保存。为避免覆盖，请指定新目录。

```powershell
D:/ComfyUI/standalone-env/python.exe -m pip install --target ../media imageio-ffmpeg==0.8.2
./scripts/media.ps1 D:/ComfyUI/Shared/output/studio/check_00001_.mp4 -Destination output/demo
```
