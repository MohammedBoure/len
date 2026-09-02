@echo off
echo ========================================================
echo Installing len CLI (ProjectLens)...
echo ========================================================
pip install -e "%~dp0"
echo.
echo ========================================================
echo [SUCCESS] len CLI is installed!
echo You can now run 'len' directly from PowerShell and CMD.
echo Example commands:
echo   len
echo   len 3
echo   len -c
echo   len -f [file]
echo   len -F [folder]
echo ========================================================
pause
