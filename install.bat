@echo off
echo ===================================================
echo Setting up FakeTransparentFix...
echo ===================================================

python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not added to your PATH.
    echo Please install Python 3.8+ and try again.
    pause
    exit /b 1
)

echo Creating local virtual environment (.venv)...
python -m venv .venv
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to create the virtual environment.
    pause
    exit /b 1
)

echo Installing dependencies into .venv...
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements.txt

IF %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Dependencies installed!
    echo.
    echo To use the tool, open CMD and run:
    echo .venv\Scripts\python main.py -i input_folder_or_image -o output_folder
    echo.
    echo The U2Net model ^(~170 MB^) downloads automatically on first run and
    echo its SHA256 checksum is verified before use.
) ELSE (
    echo.
    echo [ERROR] Failed to install dependencies.
)

pause
