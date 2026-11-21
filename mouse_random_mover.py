"""
鼠标随机移动 —— 恶搞小程序

运行后会弹出一个窗口，提示「即将开始鼠标移动，按 S 键停止」，
随后鼠标在屏幕上随机乱窜 30 秒；
过程中任何时候按下键盘上的 S 键（或 Esc），程序立即停止并退出。

特点：
- 全程只使用 Python 标准库，Windows 平台无需 pip 安装任何依赖
- S 键是全局监听，窗口失焦也能停（鼠标被抢走时很关键）
- 鼠标被持续改坐标，相当于「锁定」了操作权

运行：python mouse_random_mover.py
"""

import ctypes
import random
import sys
import time
import tkinter as tk

# ---------------- 配置区（想调花样改这里） ----------------
MOVE_SECONDS = 30        # 随机移动总时长（秒）
DELAY_SECONDS = 3        # 窗口出现后倒计时几秒开始
STEP_INTERVAL_MS = 120   # 每次跳动的间隔（毫秒），越小越疯
WINDOW_TITLE = "鼠标随机移动"
# --------------------------------------------------------

VK_S = 0x53      # S 键
VK_ESC = 0x1B    # Esc 键（保命键）

if sys.platform != "win32":
    print("这个程序依赖 Windows API，请在 Windows 上运行。")
    sys.exit(1)

user32 = ctypes.windll.user32  # noqa: E402  仅 Windows 可用


def is_key_down(vk_code: int) -> bool:
    """全局检测某个按键当前是否被按下（窗口失焦也有效）。"""
    return bool(user32.GetAsyncKeyState(vk_code) & 0x8000)


def screen_size():
    return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)


def move_mouse(x: int, y: int):
    user32.SetCursorPos(int(x), int(y))


class MousePrankApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.state = "countdown"      # countdown / running / finished
        self.deadline = 0.0
        self.started_at = 0.0
        self.jumps = 0
        self.after_id = None
        self.screen_w, self.screen_h = screen_size()

        root.title(WINDOW_TITLE)
        root.geometry("460x220")
        root.resizable(False, False)
        root.attributes("-topmost", True)
        root.configure(bg="#1e1e1e")

        self.title_label = tk.Label(
            root, text="即将开始鼠标移动",
            font=("Microsoft YaHei", 20, "bold"),
            fg="#ff6b6b", bg="#1e1e1e",
        )
        self.title_label.pack(pady=(26, 8))

        self.tip_label = tk.Label(
            root, text="按 S 键停止  （Esc 也可紧急退出）",
            font=("Microsoft YaHei", 15),
            fg="#ffd93d", bg="#1e1e1e",
        )
        self.tip_label.pack(pady=4)

        self.status_label = tk.Label(
            root, text="",
            font=("Microsoft YaHei", 13),
            fg="#bdbdbd", bg="#1e1e1e",
        )
        self.status_label.pack(pady=12)

        root.protocol("WM_DELETE_WINDOW", self.emergency_quit)

        self.start_countdown()

    # ---------- 倒计时 ----------
    def start_countdown(self):
        self.deadline = time.time() + DELAY_SECONDS
        self.tick_countdown()

    def tick_countdown(self):
        if is_key_down(VK_S) or is_key_down(VK_ESC):
            self.finish("已停止")
            return

        left = max(0, int(round(self.deadline - time.time())))
        self.status_label.config(text=f"{left} 秒后开始……（鼠标即将失控）")

        if left <= 0:
            self.start_prank()
            return

        self.after_id = self.root.after(200, self.tick_countdown)

    # ---------- 开始乱窜 ----------
    def start_prank(self):
        self.state = "running"
        self.started_at = time.time()
        self.title_label.config(text="鼠标正在随机移动中！")
        self.tick_move()

    def tick_move(self):
        if is_key_down(VK_S) or is_key_down(VK_ESC):
            self.finish("已停止（S 键退出）")
            return

        elapsed = time.time() - self.started_at
        remain = MOVE_SECONDS - elapsed
        if remain <= 0:
            self.finish("时间到，自动结束")
            return

        x = random.randint(0, self.screen_w - 1)
        y = random.randint(0, self.screen_h - 1)
        move_mouse(x, y)

        self.jumps += 1
        self.status_label.config(
            text=f"已跳动 {self.jumps} 次    剩余 {remain:.1f} 秒"
        )
        self.after_id = self.root.after(STEP_INTERVAL_MS, self.tick_move)

    # ---------- 收尾 ----------
    def finish(self, message: str):
        if self.state == "finished":
            return
        self.state = "finished"

        if self.after_id is not None:
            try:
                self.root.after_cancel(self.after_id)
            except tk.TclError:
                pass

        self.title_label.config(text=message, fg="#6bcb77")
        self.tip_label.config(text=f"共移动了 {self.jumps} 次")
        self.status_label.config(text="窗口即将关闭……")
        self.root.after(700, self.emergency_quit)

    def emergency_quit(self):
        try:
            self.root.destroy()
        except tk.TclError:
            pass


def main():
    root = tk.Tk()
    MousePrankApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
