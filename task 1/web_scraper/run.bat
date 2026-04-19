@echo off
cd /d "%~dp0"
echo Installing/Running web scraper...
if not exist venv (
    echo Creating venv...
    py -3 -m venv venv
    call venv\Scripts\activate.bat
    pip install --upgrade pip
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)
python scraper.py
pause
