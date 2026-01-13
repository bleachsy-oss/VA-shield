@echo off
chcp 65001 >nul
echo ========================================
echo   VA-Shield 应用诊断工具
echo ========================================
echo.

cd /d "%~dp0"

echo [1/5] 检查 Python...
python --version
if errorlevel 1 (
    echo [错误] Python 未安装或未添加到 PATH
    pause
    exit /b 1
)
echo [OK] Python 已安装
echo.

echo [2/5] 检查必要模块...
python -c "import streamlit; print('Streamlit:', streamlit.__version__)" 2>nul
if errorlevel 1 (
    echo [错误] Streamlit 未安装
    echo 正在安装...
    pip install streamlit
) else (
    echo [OK] Streamlit 已安装
)

python -c "import yfinance; print('yfinance: OK')" 2>nul
if errorlevel 1 (
    echo [错误] yfinance 未安装
    pip install yfinance
) else (
    echo [OK] yfinance 已安装
)

python -c "import pandas; print('pandas:', pandas.__version__)" 2>nul
if errorlevel 1 (
    echo [错误] pandas 未安装
    pip install pandas
) else (
    echo [OK] pandas 已安装
)
echo.

echo [3/5] 检查 app.py 文件...
if exist app.py (
    echo [OK] app.py 文件存在
) else (
    echo [错误] app.py 文件不存在！
    pause
    exit /b 1
)
echo.

echo [4/5] 检查语法...
python -m py_compile app.py 2>nul
if errorlevel 1 (
    echo [错误] app.py 有语法错误
    python -m py_compile app.py
    pause
    exit /b 1
) else (
    echo [OK] app.py 语法正确
)
echo.

echo [5/5] 检查端口占用...
netstat -ano | findstr :8501 >nul
if errorlevel 1 (
    echo [OK] 端口 8501 未被占用
) else (
    echo [警告] 端口 8501 已被占用
    echo 正在查找占用进程...
    netstat -ano | findstr :8501
)
echo.

echo ========================================
echo 诊断完成！
echo ========================================
echo.
echo 如果所有检查都通过，请运行 '启动应用.bat'
echo 如果仍有问题，请查看上方的错误信息
echo.
pause
python -m streamlit run app.py
python -m streamlit run app.py

