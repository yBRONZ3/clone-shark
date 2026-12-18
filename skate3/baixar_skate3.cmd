@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0baixar_skate3.ps1" > "%~dp0log_download.txt" 2>&1
echo EXIT=%ERRORLEVEL% >> "%~dp0log_download.txt"
