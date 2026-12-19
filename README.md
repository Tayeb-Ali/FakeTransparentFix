# 🚀 FakeTransparentFix (AI-Powered)

<p align="center">
  <a href="#english">🇬🇧 English</a> | <a href="#arabic">🇸🇩 العربية</a>
</p>

<a id="english"></a>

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

## 🖼️ Examples

Real input/output pairs produced with this tool (images in [`examples/`](examples/)).

### Example 1 — Fake checkerboard → true transparency

An image that *looks* transparent (checkerboard baked into the pixels) becomes a real transparent PNG:

<table>
  <tr>
    <td align="center"><img src="examples/example1_fake_checkerboard.png" width="260" alt="Before: apple on a fake checkerboard background"><br><b>Before:</b> fake checkerboard baked into the image</td>
    <td align="center"><img src="examples/example1_transparent_preview.png" width="260" alt="After: apple as a true transparent PNG shown on a teal background"><br><b>After:</b> true transparent PNG (preview on teal)</td>
  </tr>
</table>

```bash
python main.py -i examples/example1_fake_checkerboard.png -o output
# -> output/example1_fake_checkerboard.png  (real alpha channel; see examples/example1_transparent.png)
```

### Example 2 — Multi-object crop cleanup (`--keep-largest-component`)

When a tight crop accidentally contains a neighboring object (here: a Santa hat and a watermelon corner next to the snowman), the largest-component option keeps only the main subject:

<table>
  <tr>
    <td align="center"><img src="examples/example2_multi_object_before.png" width="300" alt="Before: snowman with a neighboring Santa hat in the crop"><br><b>Before:</b> snowman + Santa hat + watermelon corner</td>
    <td align="center"><img src="examples/example2_cleaned_preview.png" width="300" alt="After: only the snowman remains, on a transparent background"><br><b>After:</b> snowman only (preview on checkerboard)</td>
  </tr>
</table>

```bash
python main.py -i examples/example2_multi_object_before.png -o output --keep-largest-component --snap-alpha
# -> output/example2_multi_object_before.png  (see examples/example2_cleaned_transparent.png)
```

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

---

<a id="arabic"></a>

# 🚀 FakeTransparentFix (مدعوم بالذكاء الاصطناعي)

<p align="center">
  <a href="#english">🇬🇧 English</a> | <a href="#arabic">🇸🇩 العربية</a>
</p>

هل سئمت من تحميل صور PNG تبدو شفافة في بحث الصور ثم تكتشف أنها ذات خلفية شطرنجية مزيفة؟ 😩

**FakeTransparentFix** أداة بايثون فائقة السرعة وتعمل دون اتصال بالإنترنت، مدعومة بالذكاء الاصطناعي، صُممت خصيصًا لاكتشاف الموضوع الرئيسي في الصورة واقتلاع تلك الخلفية الشطرنجية المزيفة المزعجة (أو أي خلفية أخرى)، وإعطائك صورة PNG **شفافة حقًا**. ✨

## 🌟 لماذا هذه الأداة؟

معظم مكتبات إزالة الخلفية (مثل `rembg`) تتطلب تبعيات ثقيلة مثل `torch` و`torchvision`، أو تواجه صعوبات في تجميع الإضافات الأصلية مثل `llvmlite` على إصدارات بايثون الحديثة (3.13 / 3.14).

هذا السكربت يستخدم **ONNX Runtime** الخام و`opencv-python-headless`:
*   **صفر مشاكل تجميع!**
*   **سرعة لا تُصدق!**
*   **تبعيات خفيفة!**
*   **يعمل بالكامل دون اتصال!** (يحتاج الإنترنت مرة واحدة فقط لتنزيل نموذج U2Net ‏170MB).

---

## 💻 التثبيت

جعلنا الأمر بسيطًا بسكربت واحد.

### 🍎 Mac / 🐧 Linux
شغّل سكربت التثبيت في الطرفية:
```bash
chmod +x install.sh
./install.sh
```
ينشئ السكربت بيئة افتراضية محلية `.venv` (دون أي تثبيت على النظام ككل) ويعرض أمر التشغيل الدقيق.

### 🪟 Windows
انقر نقرًا مزدوجًا على ملف `install.bat`، أو شغّله من موجه الأوامر/PowerShell:
```bat
install.bat
```
ينشئ أيضًا `.venv` محلية ويعرض أمر التشغيل.

> **التثبيت اليدوي (يُوصى ببيئة افتراضية):**
> ```bash
> python3 -m venv .venv
> .venv/bin/python -m pip install -r requirements.txt   # على Windows: .venv\Scripts\python
> ```

> يُنزَّل نموذج U2Net ‏(~170 MB) عند أول تشغيل؛ ويُتحقق من مجموع SHA256 الخاص به قبل تحميله.

---

## 🚀 الاستخدام

استخدام الأداة سهل للغاية! شغّل `main.py` فقط.

### معالجة ملف واحد:
```bash
python main.py -i downloaded_image_with_fake_bg.jpg -o my_clean_images
```

### معالجة مجلد كامل (الوضع الجماعي):
هل لديك مجلد كامل من الصور ذات الشفافية المزيفة؟ عالجها كلها دفعة واحدة!
```bash
python main.py -i path/to/messy/images -o path/to/clean/images
```

سيكتشف السكربت تلقائيًا الموضوع، ويولّد قناع ألفا، ويدمجه، ويحفظ النتيجة كصورة PNG شفافة حقيقية (أو بالصيغة المطلوبة).

### الخيارات:
| الخيار | الوصف |
|---|---|
| `-i, --input` | ملف الصورة أو المجلد المراد معالجته (مطلوب) |
| `-o, --output` | مجلد الإخراج (الافتراضي: `output`) |
| `--model-path` | مسار ملف `u2net.onnx` (الافتراضي: `u2net.onnx` في مجلد العمل؛ يُنزَّل ويُتحقق من مجموعه إذا غاب) |
| `--snap-alpha` | ضبط قيم الألفا القريبة من الشفافة إلى 0 والقريبة من العتامة إلى 255 |
| `--keep-largest-component` | إبقاء أكبر مكوّن في القناع فقط، مع إزالة بقع الخلفية الشاردة |

رموز الخروج: `0` = نجاح كل الصور، `1` = فشل صورة واحدة على الأقل، `2` = مسار إدخال غير صالح. يُطبع ملخص في نهاية المعالجة الجماعية (`Done: N processed, M failed.`).

---

## 🖼️ أمثلة

أزواج مدخلات/مخرجات حقيقية أُنتجت بهذه الأداة (الصور في [`examples/`](examples/)).

### المثال 1 — شطرنج مزيف ← شفافية حقيقية

صورة *تبدو* شفافة (لوحة شطرنج مطبوعة داخل البكسلات) تصبح صورة PNG شفافة حقيقية:

<table>
  <tr>
    <td align="center"><img src="examples/example1_fake_checkerboard.png" width="260" alt="قبل: تفاحة على خلفية شطرنجية مزيفة"><br><b>قبل:</b> لوحة شطرنج مطبوعة داخل الصورة</td>
    <td align="center"><img src="examples/example1_transparent_preview.png" width="260" alt="بعد: تفاحة كصورة شفافة حقيقية معروضة على خلفية خضراء مزرقة"><br><b>بعد:</b> PNG شفافة حقيقية (معاينة على خلفية خضراء مزرقة)</td>
  </tr>
</table>

```bash
python main.py -i examples/example1_fake_checkerboard.png -o output
# ← output/example1_fake_checkerboard.png  (قناة ألفا حقيقية؛ انظر examples/example1_transparent.png)
```

### المثال 2 — تنظيف قصّة متعددة العناصر (`--keep-largest-component`)

عندما تحتوي قصّة ضيقة بالخطأ على عنصر مجاور (هنا: قبعة سانتا وزاوية بطيخ بجانب رجل الثلج)، يبقي خيار أكبر مكوّن الموضوع الرئيسي فقط:

<table>
  <tr>
    <td align="center"><img src="examples/example2_multi_object_before.png" width="300" alt="قبل: رجل ثلج مع قبعة سانتا مجاورة داخل القصّة"><br><b>قبل:</b> رجل ثلج + قبعة سانتا + زاوية بطيخ</td>
    <td align="center"><img src="examples/example2_cleaned_preview.png" width="300" alt="بعد: بقي رجل الثلج فقط على خلفية شفافة"><br><b>بعد:</b> رجل الثلج فقط (معاينة على لوحة شطرنج)</td>
  </tr>
</table>

```bash
python main.py -i examples/example2_multi_object_before.png -o output --keep-largest-component --snap-alpha
# ← output/example2_multi_object_before.png  (انظر examples/example2_cleaned_transparent.png)
```

---

## 🧠 كيف يعمل

تحت الغطاء، تستخدم هذه الأداة بنية **U2Net** الشهيرة (نفس العقل خلف `rembg`) لكنها تجردها من الزوائد.

تقرأ الصورة باستخدام OpenCV، وتطبع قيم RGB، وتمررها عبر الشبكة العصبية ONNX المجمّعة مسبقًا، وتطبع القناع الناتج، ثم تدمج قناة الألفا عائدة إلى الصورة الأصلية مع الحفاظ على أقصى دقة لونية.

---

## 🤝 المساهمة والدعم

إذا وفّرت عليك هذه الأداة عناء الأقنعة اليدوية في Photoshop، **ضع نجمة ⭐ على المستودع!** فهذا يساعدنا كثيرًا.

وجدت خطأ؟ لديك فكرة؟ افتح Issue أو أرسل Pull Request.

---

## 📜 الترخيص

ترخيص MIT — حر للاستخدام الشخصي والتجاري!
