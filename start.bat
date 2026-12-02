@echo off
rem Double-click to preview the Quwwat Group website locally.
cd /d "%~dp0"
start "" http://localhost:5180/
python serve.py --port 5180
pause
