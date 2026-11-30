@echo off
chcp 65001 >nul
title 环境检测与自动安装

echo ===================================================
echo   步骤 1：基础运行环境检测（自动安装）
echo ===================================================
echo.

:: 检查 winget 是否可用
where winget >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 未找到 winget 命令。请确保系统是 Windows 10 1809 或更高版本。
    echo    你也可以手动安装 Node.js 和 Python。
    pause
    exit /b 1
)
echo ✅ winget 可用。

:: 1. 检查/安装 Node.js (LTS)
node -v >nul 2>&1
if %errorlevel% neq 0 (
    echo ⏳ 正在通过 winget 自动安装 Node.js LTS...
    winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo ❌ Node.js 自动安装失败，请手动安装：https://nodejs.org/zh-cn/
        pause
        exit /b 1
    )
) else (
    echo ✅ Node.js 已安装。
)

:: 2. 检查/安装 Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⏳ 正在通过 winget 自动安装 Python 3.12...
    winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo ❌ Python 自动安装失败，请手动安装（务必勾选 "Add Python to PATH"）：https://www.python.org/downloads/
        pause
        exit /b 1
    )
) else (
    echo ✅ Python 已安装。
)

:: 3. 检查 MySQL (服务是否在运行)
sc query MySQL80 >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ 未检测到 MySQL80 服务。
    echo    如果未安装 MySQL，请手动下载安装（需要设置 root 密码）：
    echo    https://dev.mysql.com/downloads/installer/
    echo    安装完成后，请务必确保 MySQL 服务已启动。
) else (
    echo ✅ MySQL80 服务已安装。
)

echo.
echo 🎉 环境检测/安装完成！
echo ⚠️ 注意：如果本次脚本安装了 Node.js 或 Python，请【关闭此窗口】，再重新双击运行【2.安装依赖并建库.bat】。
echo    如果都已安装，可以直接进行下一步。
pause