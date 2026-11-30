@echo off
chcp 65001 >nul
title 安装依赖与数据库配置

echo ===================================================
echo   步骤 2：安装依赖与自动配置数据库
echo ===================================================
echo.

:: 1. 安装 pnpm (如果尚未安装)
where pnpm >nul 2>&1
if %errorlevel% neq 0 (
    echo ⏳ pnpm 未安装，正在通过 winget 自动安装...
    winget install --id pnpm.pnpm -e --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo ⚠️ 通过 winget 安装 pnpm 失败，尝试使用 npm 安装...
        call npm install -g pnpm
    )
    echo ✅ pnpm 安装完成。
)

:: 2. 配置 pnpm 镜像源
echo ⏳ 配置 pnpm 国内镜像源...
call pnpm config set registry https://registry.npmmirror.com/
echo ✅ pnpm 镜像源配置完成。

:: 3. 安装 Python 依赖
echo ⏳ 正在安装 Python 依赖...
pip install flask pymysql -i https://pypi.tuna.tsinghua.edu.cn/simple
if %errorlevel% neq 0 (
    echo ❌ Python 依赖安装失败，请检查网络或 pip 配置。
    pause
    exit /b 1
)
echo ✅ Python 依赖安装完成。

:: 4. 安装前端依赖 (使用 pnpm)
echo ⏳ 正在安装前端依赖 (使用 pnpm)... 这可能需要几分钟。
call pnpm install
if %errorlevel% neq 0 (
    echo ❌ 前端依赖安装失败。
    pause
    exit /b 1
)
echo ✅ 前端依赖安装完成。

:: 5. 配置数据库密码
echo.
echo ===================================================
echo   数据库配置
echo ===================================================
echo ⚠️ 建议密码只包含字母和数字，避免使用特殊符号。
set /p MYSQL_PWD="👉 请输入您的 MySQL root 密码（若没有密码请直接回车）: "

echo 正在将密码写入配置文件...
powershell -Command "(Get-Content 'backend\app.py') -replace 'YOUR_MYSQL_PASSWORD', '%MYSQL_PWD%' | Set-Content 'backend\app.py'"
powershell -Command "(Get-Content 'backend\init_db.py') -replace 'YOUR_MYSQL_PASSWORD', '%MYSQL_PWD%' | Set-Content 'backend\init_db.py'"

echo 正在连接 MySQL 并自动建库建表...
python backend\init_db.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ 数据库初始化失败！请查看上方的错误信息。
    echo    常见原因：MySQL 服务未启动，或 root 密码不正确。
    echo    请检查后，关闭此窗口重新运行本脚本。
    pause
    exit /b 1
)

echo.
echo ===================================================
echo 🎉 依赖安装与数据库初始化全部完成！
echo 以后日常开发，只需双击运行【3.启动项目.bat】即可。
echo ===================================================
pause