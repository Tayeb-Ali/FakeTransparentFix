# 🚀 FakeTransparentFix (AI-Powered)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/ONNX_Runtime-Accelerated-orange.svg" alt="ONNX">
  <img src="https://img.shields.io/github/stars/tayeb-ali/FakeTransparentFix?style=social" alt="GitHub stars">
</p>

Are you tired of downloading PNG images that look transparent on Google Images but turn out to have a **fake checkerboard background**? 😩 

**FakeTransparentFix** is an ultra-fast, offline, and AI-powered Python tool designed specifically to detect the main subject of your image, rip out that annoying fake checkerboard background (or any background), and give you a beautiful, *truly* transparent PNG. ✨

## 🌟 Why this tool?

Most background removal libraries (like `rembg`) require heavy dependencies like `torch`, `torchvision`, or struggle to compile native extensions like `llvmlite` on newer Python versions (3.13 / 3.14). 

This script uses **raw ONNX Runtime** and `opencv-python-headless`.
*   **Zero compilation issues!**
*   **Incredibly fast!**
*   **Lightweight dependencies!**
*   **Fully Offline!** (Requires internet only once to download the 170MB U2Net AI model).

---

## 💻 Installation

We've made it as simple as running a single script.

### 🍎 Mac / 🐧 Linux
Run the installation script in your terminal:
```bash
chmod +x install.sh
./install.sh
```
The script creates a project-local `.venv` (no system-wide installs) and prints the exact run command.

### 🪟 Windows
Double-click the `install.bat` file, or run it in your Command Prompt/PowerShell:
```bat
install.bat
```
This also creates a local `.venv` and prints the run command.

> **Manual Install (virtual environment recommended):**
> ```bash
> python3 -m venv .venv
> .venv/bin/python -m pip install -r requirements.txt   # Windows: .venv\Scripts\python
> ```

> The U2Net model (~170 MB) downloads on first run; its SHA256 checksum is verified before it is loaded.

---

## 🚀 Usage

Using the tool is incredibly easy. Just run `main.py`!

### Process a single file:
```bash
python main.py -i downloaded_image_with_fake_bg.jpg -o my_clean_images
```

### Process a whole folder (Batch Mode):
Have a folder full of fake transparent images? Process them all at once!
```bash
python main.py -i path/to/messy/images -o path/to/clean/images
```

The script will automatically detect the subject, generate an alpha mask, merge it, and save the result as a true transparent PNG or output format.

### Options:
| Flag | Description |
|---|---|
| `-i, --input` | Input image file or folder (required) |
| `-o, --output` | Output folder (default: `output`) |
| `--model-path` | Path to `u2net.onnx` (default: `u2net.onnx` in the working directory; downloaded + checksum-verified if missing) |
| `--snap-alpha` | Snap near-transparent alpha to 0 and near-opaque alpha to 255 |
| `--keep-largest-component` | Keep only the largest mask component, removing stray background blobs |

Exit codes: `0` = all images processed, `1` = at least one image failed, `2` = invalid input path. A summary (`Done: N processed, M failed.`) is printed at the end of batch runs.

---

## 🧠 How it Works

Under the hood, this tool utilizes the highly acclaimed **U2Net** architecture (the same brain behind `rembg`), but strips away the bloat. 

It reads an image using OpenCV, normalizes the RGB values, passes it through the pre-compiled ONNX neural network, normalizes the resulting mask, and merges the alpha channel back into the original image preserving maximum color fidelity.

---

## 🤝 Contributing & Support

If this tool saved you a headache (and from manually masking checkerboards in Photoshop), **please leave a ⭐ Star on this repository!** It helps others find it.

Found a bug? Have an idea? Open an issue or submit a Pull Request.

---

## 📜 License

MIT License - Free for personal and commercial use!

---

## 🔍 SEO & Keywords
**Keywords:** `FakeTransparentFix`, `TrueAlpha`, `PurePNG`, `AlphaRip`, `ClearPixel`, `NoFakeBG`, `DeChecker`, `ONNX-BgRemover`, `SmartAlpha`, `LiteBg`, `Remove Fake Checkerboard Background`, `AI Background Removal Python`, `U2Net ONNX Python Background Remover`.
