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

echo Installing dependencies from requirements.txt...
python -m pip install -r requirements.txt

IF %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Dependencies installed!
    echo.
    echo To use the tool, open CMD and run:
    echo python main.py -i input_folder_or_image -o output_folder
) ELSE (
    echo.
    echo [ERROR] Failed to install dependencies.
)

pause
