@echo off
chcp 65001 >nul
setlocal

echo ============================================
echo   打包 鼠标随机移动 为单文件 exe
echo ============================================
echo.

where python >nul 2>nul
if errorlevel 1 (
    echo [错误] 没找到 python，请先安装 Python 3 并勾选 Add to PATH
    pause
    exit /b 1
)

echo [1/3] 安装 PyInstaller ...
python -m pip install --upgrade pip >nul
python -m pip install pyinstaller
if errorlevel 1 (
    echo [错误] PyInstaller 安装失败，检查网络
    pause
    exit /b 1
)

echo.
echo [2/3] 开始打包 ...
python -m PyInstaller --onefile --noconsole --name MouseRandomMover mouse_random_mover.py
if errorlevel 1 (
    echo [错误] 打包失败
    pause
    exit /b 1
)

echo.
echo [3/3] 完成！exe 在 dist\MouseRandomMover.exe
echo.
pause
