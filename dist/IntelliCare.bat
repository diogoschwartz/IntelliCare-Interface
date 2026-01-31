@echo off
cd /d "%~dp0"
python -m zipfile -e IntelliCare.zip "%TEMP%\IntelliCare" && cd "%TEMP%\IntelliCare" && python main.py
