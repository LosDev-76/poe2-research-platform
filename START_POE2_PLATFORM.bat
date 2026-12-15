@echo off
title PoE 2 Research Platform
cd /d "%~dp0"
set PY=
where py >nul 2>nul && set PY=py
if not defined PY where python >nul 2>nul && set PY=python
if not defined PY (
  echo Python 3 was not found. Install it from https://www.python.org/downloads/
  echo You can still browse offline by double-clicking index.html
  pause
  exit /b 1
)
echo Starting local research server on http://127.0.0.1:8765 ...
start "PoE2 Server" /min %PY% server.py
timeout /t 2 /nobreak >nul
where chrome >nul 2>nul && (start chrome http://127.0.0.1:8765) || (start "" http://127.0.0.1:8765)
echo Server is running in the minimized "PoE2 Server" window. Close it to stop.
pause
