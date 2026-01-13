@echo off
chcp 65001 >nul
echo ========================================
echo   VA-Shield 投资管理系统
echo ========================================
echo.
echo 正在启动应用...
echo.
cd /d "%~dp0"

echo 检查 Python 环境...
python --version
if errorlevel 1 (
    echo 错误: 找不到 Python！请确保已安装 Python 并添加到 PATH。
    pause
    exit /b 1
)

echo.
echo 检查必要模块...
python -c "import streamlit; import yfinance; import pandas; print('所有模块检查通过！')" 2>nul
if errorlevel 1 (
    echo 警告: 某些模块可能未安装，正在尝试安装...
    pip install -r requirements.txt
)

echo.
echo 启动 Streamlit 应用...
echo 提示: 如果出现邮箱输入提示，直接按回车跳过即可
echo.
python -m streamlit run app.py --server.headless false
pause
