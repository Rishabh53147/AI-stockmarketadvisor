@echo off
title Stock Trading AI Bot Runner
cd /d "%~dp0"

echo Activating virtual environment...
call stockM\Scripts\activate.bat

echo Running Master Trading Pipeline...
python main.py

echo.
echo ========================================
echo Execution finished. Press any key to exit.
echo ========================================
pause >nul