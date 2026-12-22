# AI Video Studio

[直接拖入 ComfyUI 的可视化工作流及配音安装说明](workflows/visual/)。常用入口为 balanced.json。

通用本地视频平台，当前复用 Windows ComfyUI Desktop 目录布局。详见 [测试记录](PROJECT_STATUS.md) 和 [工作流](workflows/README.md)。

## Windows / PowerShell 7

首次安装可从 [ComfyUI 官方](https://www.comfy.org/download) 获取 Desktop。以下命令按本机路径编写，其他机器按实际环境修改。使用仓库根目录。

```powershell
$p='D:/ComfyUI/ComfyUI/.venv/Scripts/python.exe'
& $p scripts/check_environment.py
./scripts/start.ps1
```

优先复用 127.0.0.1:8188 的 Comfy Desktop，未运行时才启动禁用插件与 API 节点的实例。另开终端，重新设置 $p 后执行以下命令。若本机已有服务及测试图，请跳过启动和 fixtures。

```powershell
& $p scripts/run.py workflows/check.api.json
& $p scripts/fixtures.py
```

仅在确认模型许可及下载预算后运行下列安装命令。空目录约 65 GB，本机已有全部必需文件，无需下载。脚本读取匹配的 Desktop YAML，多个配置可用第二参数指定 YAML 文件名。需要 curl.exe 和 Python 3.11+，下载中断可重跑，校验失败需先检查对应文件。test_h3 最多等待文件 18 小时，校验通过才按顺序执行四项测试，失败即停。

```powershell
& $p scripts/install_h3.py D:/ComfyUI/Shared/models
& $p scripts/test_h3.py D:/ComfyUI/Shared/models
```

独立后处理示例，默认使用 Windows SAPI，声音语言取决于系统。视频输出为静音，配音和伴奏单独保存。为避免覆盖，请指定新目录。

```powershell
D:/ComfyUI/standalone-env/python.exe -m pip install --target ../media imageio-ffmpeg==0.8.2
./scripts/media.ps1 D:/ComfyUI/Shared/output/studio/check_00001_.mp4 -Destination output/demo
```

推荐从 [RTX 5070 Ti 实测预设](workflows/5070ti/) 的 balanced.api.json 开始。

