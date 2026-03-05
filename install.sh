#!/bin/bash
# Install script for Mac/Linux

echo "🚀 Setting up FakeTransparentFix..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or newer."
    exit 1
fi

echo "📦 Installing required dependencies..."
# Trying to install dependencies, breaking system packages if required by newer Python environments (like MacOS Homebrew)
python3 -m pip install -r requirements.txt --break-system-packages || python3 -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
    echo ""
    echo "🎉 You can now use the tool:"
    echo "python3 main.py -i input_folder_or_file -o output_folder"
else
    echo "❌ Failed to install dependencies. Please check your Python environment."
fi
