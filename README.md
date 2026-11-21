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

## 自定义图标（可以改！）

默认打包出来是个普通 exe 图标，看起来一眼假。想让它在桌面上更像一个“正经软件”（比如伪装成文件夹、PDF、小游戏），有三种改法：

### 方法一：只改桌面快捷方式的图标（最简单，不用重打包）

1. 把 exe 拖到桌面
2. 右键 exe → **创建快捷方式**
3. 右键快捷方式 → **属性** → **更改图标**
4. 选一个 `.ico` 文件 → 确定

> 局限：只有快捷方式换了皮，exe 文件本身还是默认图标。适合发自己电脑上整活。

### 方法二：改 exe 本体图标（推荐，要重新打包）

打包时多加一个 `--icon` 参数：

```bash
pyinstaller --onefile --noconsole --icon=app.ico --name MouseRandomMover mouse_random_mover.py
```

GitHub Actions 那边只需要把 workflow 里这一行加上 `--icon=app.ico`（并把 ico 文件一起放进仓库）。

### 方法三：已经打好 exe 了，懒得重打包

用 **Resource Hacker**（免费工具）打开 exe → 展开 `Icon` 资源 → 右键替换 → 保存。

> 缺点：手工改过资源的 exe 有时会被杀软误报，不入重打包干净。

### ⚠️ 图标小提醒

- 必须是 **.ico** 格式，不能直接把 png 改名成 ico
- 建议包含 **256×256**、48、32、16 多个尺寸，否则任务栏/大图标下会模糊
- 把 png 转 ico 可以用在线工具，或用 Python：

```python
from PIL import Image
img = Image.open("icon.png")
img.save("app.ico", sizes=[(256,256),(48,48),(32,32),(16,16)])
```

## 恶搞玩法（适度就好）

拿到 exe 之后可以这么整朋友：

1. **换成“正经软件”的图标和名字**（比如“系统优化工具.exe”、“照片备份.exe”），丢到桌面看着毫不违和
2. 提前把 `DELAY_SECONDS` 改小、`STEP_INTERVAL_MS` 改大，让节奏更抓狂
3. 对方一脸慌的时候，提醒他：**按 S 键就停**（窗口上也写着）

> 友情提示：只限朋友之间玩笑、只在自己或已同意的设备上跑；别在公司/学校公共电脑、别改成让人以为中毒的危言耸听弹窗，也别真让鼠标一直跑不放——玩完记得告诉人家怎么停。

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
