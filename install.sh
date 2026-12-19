#!/bin/bash
# Install script for Mac/Linux
#
# Creates a project-local virtual environment (.venv) instead of
# installing into the system Python. This avoids --break-system-packages
# and keeps your global environment untouched.

set -e

echo "🚀 Setting up FakeTransparentFix..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or newer."
    exit 1
fi

echo "📦 Creating local virtual environment (.venv)..."
python3 -m venv .venv

echo "📦 Installing required dependencies into .venv..."
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

echo "✅ Dependencies installed successfully!"
echo ""
echo "🎉 You can now use the tool:"
echo "  .venv/bin/python main.py -i input_folder_or_file -o output_folder"
echo ""
echo "The U2Net model (~170 MB) downloads automatically on first run and"
echo "its SHA256 checksum is verified before use."
