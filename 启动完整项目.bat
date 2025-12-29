@echo off
chcp 65001 >nul
title 水果识别系统 - 完整启动

echo ========================================
echo 🍎 水果识别系统 - 完整启动
echo ========================================
echo.
echo 正在启动前端和后端服务...
echo.

REM 启动后端 (Flask)
echo [1/2] 启动后端服务 (Flask)...
start "后端服务 - Flask" cmd /k "call venv\Scripts\activate && python backend\app.py"
timeout /t 3 /nobreak >nul

REM 启动前端 (Vite)
echo [2/2] 启动前端服务 (Vite)...
start "前端服务 - Vite" cmd /k "cd web-frontend && npm run dev"
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo ✅ 服务启动完成！
echo ========================================
echo.
echo 📡 后端地址: http://localhost:5000
echo 🌐 前端地址: http://localhost:3000
echo.
echo 💡 提示:
echo   - 前端会自动打开浏览器
echo   - 关闭窗口即可停止服务
echo   - 两个服务窗口会分别显示
echo.
echo ========================================

REM 等待 3 秒后打开浏览器
timeout /t 3 /nobreak >nul
start http://localhost:3000

echo.
echo 按任意键关闭此窗口...
pause >nul
