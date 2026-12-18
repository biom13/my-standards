@echo off
chcp 65001 >nul
title Cai dat / Cap nhat My Work Standards

echo ================================================
echo   CAI DAT / CAP NHAT MY WORK STANDARDS PLUGIN
echo ================================================
echo.

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$ErrorActionPreference = 'Stop'; " ^
  "$dest = Join-Path $env:USERPROFILE '.gemini\config\plugins\my-standards'; " ^
  "$zip = Join-Path $env:TEMP 'my-standards.zip'; " ^
  "$tmp = Join-Path $env:TEMP 'my-standards-extract'; " ^
  "Write-Host '1. Dang tai ban moi nhat tu GitHub...' -ForegroundColor Cyan; " ^
  "Invoke-WebRequest -Uri 'https://github.com/biom13/my-standards/archive/refs/heads/main.zip' -OutFile $zip; " ^
  "Write-Host '2. Dang giai nen va cai dat plugin...' -ForegroundColor Cyan; " ^
  "if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }; " ^
  "Expand-Archive -Path $zip -DestinationPath $tmp -Force; " ^
  "if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }; " ^
  "New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null; " ^
  "Move-Item -Path (Join-Path $tmp 'my-standards-main') -Destination $dest; " ^
  "Remove-Item $zip, $tmp -Recurse -Force; " ^
  "if (Get-Command python -ErrorAction SilentlyContinue) { " ^
  "  Write-Host '3. Dang cai thu vien Python (python-docx, openpyxl)...' -ForegroundColor Cyan; " ^
  "  python -m pip install --upgrade -r (Join-Path $dest 'requirements.txt'); " ^
  "} else { " ^
  "  Write-Host '3. Bo qua cai thu vien Python (may chua cai Python).' -ForegroundColor Yellow; " ^
  "}; " ^
  "Write-Host ''; " ^
  "Write-Host ('HOAN TAT! Plugin da duoc cai vao: ' + $dest) -ForegroundColor Green"

if %errorlevel% neq 0 (
  echo.
  echo [LOI] Khong the cai dat. Kiem tra lai ket noi mang hoac trang thai Public cua repo.
)

echo.
pause
