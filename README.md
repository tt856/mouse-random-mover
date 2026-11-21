# 恶搞程序（鼠标随机移动）

一个用于整活的 Python 小程序：弹出窗口提示后，鼠标开始在屏幕上随机乱窜 30 秒，按 **S** 键立即停止并退出。

## 功能

- 弹出窗口，写着「即将开始鼠标移动，按 S 键停止」
- 3 秒倒计时后，鼠标开始随机移动，持续 30 秒
- 全程全局监听 **S 键**，窗口失去焦点也能停
- 另外提供 **Esc** 作为紧急退出键
- 到时间自动结束，窗口自动关闭

## 直接运行（源码方式）

Windows + Python 3（自带 tkinter，不需要装任何第三方库）：

```bash
python mouse_random_mover.py
```

> 程序使用 Windows API（`SetCursorPos` / `GetAsyncKeyState`），只在 Windows 上可用。

## 打包成 exe

### 方式一：本地双击脚本（推荐）

双击仓库里的 `build_exe.bat`，会自动安装 PyInstaller 并打包，
产物在 `dist\MouseRandomMover.exe`，单文件、双击即用、不需要装 Python。

手动等效命令：

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MouseRandomMover mouse_random_mover.py
```

### 方式二：GitHub Actions 云端打包（不用本地环境）

仓库内置 `.github/workflows/build-exe.yml`，推送到 `main` 后自动在 Windows 机器上打包：

1. 打开仓库的 **Actions** 标签页
2. 等 `Build EXE` 跑绿
3. 在该次运行页底部下载 **Artifacts → MouseRandomMover**
4. 解压得到 `MouseRandomMover.exe`

也可以手动触发：Actions → Build EXE → Run workflow。

## 可调参数

打开 `mouse_random_mover.py` 顶部的配置区即可修改：

| 变量 | 含义 | 默认 |
| --- | --- | --- |
| `MOVE_SECONDS` | 随机移动总时长（秒） | 30 |
| `DELAY_SECONDS` | 窗口出现后倒计时几秒开始 | 3 |
| `STEP_INTERVAL_MS` | 每次跳动的间隔（毫秒），越小越快 | 120 |

## 技术实现

| 能力 | 实现 |
| --- | --- |
| 窗口界面 | `tkinter`（Python 标准库） |
| 移动鼠标 | `ctypes` 调用 `user32.SetCursorPos` |
| 全局按键检测 | `ctypes` 调用 `user32.GetAsyncKeyState`（窗口失焦也有效） |
| 主循环 | `tkinter.after` 定时回调，不阻塞界面 |

## 免责提示

娱乐用途，请只在自己或已获得同意的设备上运行。鼠标被抢走时按 **S** 或 **Esc** 随时退出，程序 30 秒后也会自动结束。
