@echo off
title Agent Co. server
cd /d "%~dp0"
start "" cmd /c "timeout /t 2 /nobreak >nul & start http://localhost:4317"
node app\server.js
if errorlevel 1 pause
