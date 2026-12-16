# Script cài đặt nhanh thư viện Python cho plugin My Work Standards (Windows)
$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Dang cai dat thu vien Python (python-docx, openpyxl)..." -ForegroundColor Cyan
python -m pip install --upgrade -r (Join-Path $scriptDir "requirements.txt")
Write-Host "Hoan tat! Plugin My Work Standards da san sang." -ForegroundColor Green
