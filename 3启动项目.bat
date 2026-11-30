@echo off
chcp 65001 >nul
title 项目启动中心

echo 正在启动后端服务...
start "Python 后端服务" cmd /c "python backend\app.py"

echo 正在启动前端开发服务器...
start "Vue 前端服务" cmd /c "pnpm run dev"

echo.
echo 服务正在启动中，请稍等片刻...
timeout /t 3 >nul

echo 正在为您打开浏览器...
start http://localhost:5173

echo.
echo 启动完成！请不要关闭弹出的两个黑窗口。
echo 你可以安全地关闭当前的引导窗口。
timeout /t 5 >nul
exit