@echo off
setlocal
cd /d "%~dp0"
py -3.14 --version
if errorlevel 1 goto missing_python
if exist ".venv314\Scripts\python.exe" goto install
py -3.14 -m venv .venv314
if errorlevel 1 goto install_error
:install
.venv314\Scripts\python.exe -m pip install --upgrade pip
if errorlevel 1 goto install_error
.venv314\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
if errorlevel 1 goto install_error
.venv314\Scripts\python.exe -m streamlit run streamlit_app.py
pause
exit /b
:missing_python
echo Python 3.14 was not found. Check py -3.14 --version in PowerShell.
pause
exit /b 1
:install_error
echo Setup failed. Copy the error message above for troubleshooting.
pause
exit /b 1
