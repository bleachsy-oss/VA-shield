# VA-Shield 投资管理系统启动脚本
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  VA-Shield 投资管理系统" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 切换到脚本所在目录
Set-Location $PSScriptRoot

# 检查 app.py 是否存在
if (-not (Test-Path "app.py")) {
    Write-Host "错误: 找不到 app.py 文件！" -ForegroundColor Red
    pause
    exit
}

Write-Host "正在启动 Streamlit 应用..." -ForegroundColor Green
Write-Host ""

# 运行 Streamlit
python -m streamlit run app.py
