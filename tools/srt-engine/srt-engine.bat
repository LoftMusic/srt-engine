@echo off
chcp 65001 > nul
cd /d "%~dp0"
python srt_engine.py "%~1"
pause
