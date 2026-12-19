import hashlib
import os
import cv2
import numpy as np
import onnxruntime as ort
import argparse
import urllib.request
import sys

MODEL_URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx"
MODEL_PATH = "u2net.onnx"
# SHA256 of the model asset above (verified 2026-12-19). Downloads are
# checked against it so a truncated or tampered file fails loudly
# instead of crashing the ONNX session later.
MODEL_SHA256 = "8d10d2f3bb75ae3b6d527c77944fc5e7dcd94b29809d47a739a7a728a912b491"

def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def download_model(model_path=MODEL_PATH):
    if os.path.exists(model_path) and _sha256(model_path) == MODEL_SHA256:
        return
    print(f"Downloading U2Net model to {model_path}...")
    try:
        urllib.request.urlretrieve(MODEL_URL, model_path)
    except Exception as e:
        print(f"Error downloading model: {e}")
        sys.exit(1)
    digest = _sha256(model_path)
    if digest != MODEL_SHA256:
        print(f"Error: model checksum mismatch (got {digest[:12]}..., expected {MODEL_SHA256[:12]}...).")
        print("Refusing to load an unverified model file; delete it and retry.")
        sys.exit(1)
    print("Download complete (checksum verified).")

def load_model(model_path=MODEL_PATH):
    download_model(model_path)
    print("Loading ONNX model...")
    # Suppress warnings
    options = ort.SessionOptions()
    options.log_severity_level = 3
    return ort.InferenceSession(model_path, options)

def _keep_largest_component(mask):
    """Zero every mask region except the largest connected component.

    Semi-transparent edge pixels next to the kept region are preserved
    (one-pixel dilation), so anti-aliased outlines are not clipped.
    """
    _, labels, stats, _ = cv2.connectedComponentsWithStats((mask > 128).astype(np.uint8), connectivity=8)
    if len(stats) <= 2:  # background only, or background + one component
        return mask
    largest_label = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    keep = (labels == largest_label).astype(np.uint8)
    keep = cv2.dilate(keep, np.ones((3, 3), np.uint8))
    return np.where(keep > 0, mask, 0).astype(np.uint8)

def process_image(session, img_path, out_path, snap_alpha=False, keep_largest_component=False):
    img = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False

    # If image already has alpha channel, we might want to drop it for the mask prediction
    if len(img.shape) == 3 and img.shape[2] == 4:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    elif len(img.shape) == 2:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    else:
        img_rgb = img

    original_img = img_rgb.copy()
    h, w = img_rgb.shape[:2]

    # Preprocessing
    resized_img = cv2.resize(img_rgb, (320, 320))
    resized_img = resized_img.astype(np.float32)
    resized_img = (resized_img - np.array([123.675, 116.28, 103.53], dtype=np.float32)) / np.array([58.395, 57.12, 57.375], dtype=np.float32)
    resized_img = np.transpose(resized_img, (2, 0, 1))
    resized_img = np.expand_dims(resized_img, axis=0)

    # Inference
    input_name = session.get_inputs()[0].name
    result = session.run(None, {input_name: resized_img})

    # Post-processing mask
    mask = result[0][0, 0, :, :]
    span = float(mask.max() - mask.min())
    if span <= 0:
        mask = np.zeros((h, w), dtype=np.uint8)
    else:
        mask = (mask - mask.min()) / span
        mask = (mask * 255).astype(np.uint8)
        mask = cv2.resize(mask, (w, h))

    if keep_largest_component:
        mask = _keep_largest_component(mask)
    if snap_alpha:
        mask = mask.copy()
        mask[mask < 10] = 0
        mask[mask > 245] = 255

    # Merge
    b, g, r = cv2.split(original_img)
    rgba = [b, g, r, mask]
    result_img = cv2.merge(rgba)

    return bool(cv2.imwrite(out_path, result_img))

def main():
    parser = argparse.ArgumentParser(description="FakeTransparentFix - Remove fake checkerboard transparency accurately.")
    parser.add_argument("-i", "--input", required=True, help="Input directory containing images or path to a single image.")
    parser.add_argument("-o", "--output", default="output", help="Output directory to save processed images (default: 'output').")
    parser.add_argument("--model-path", default=MODEL_PATH, help="Path to u2net.onnx (default: 'u2net.onnx' in the working directory).")
    parser.add_argument("--snap-alpha", action="store_true", help="Snap near-transparent alpha to 0 and near-opaque alpha to 255.")
    parser.add_argument("--keep-largest-component", action="store_true", help="Keep only the largest mask component (removes stray background blobs).")

    args = parser.parse_args()

    if not os.path.exists(args.output):
        os.makedirs(args.output)

    session = load_model(args.model_path)
    processed = 0
    failed = 0

    if os.path.isfile(args.input):
        out_file = os.path.join(args.output, os.path.basename(args.input))
        print(f"Processing: {args.input}")
        if process_image(session, args.input, out_file, snap_alpha=args.snap_alpha, keep_largest_component=args.keep_largest_component):
            print(f"Success! Saved to {out_file}")
            processed += 1
        else:
            failed += 1
    elif os.path.isdir(args.input):
        valid_exts = ('.png', '.jpg', '.jpeg', '.webp')
        for filename in sorted(os.listdir(args.input)):
            if filename.lower().endswith(valid_exts):
                in_file = os.path.join(args.input, filename)
                out_file = os.path.join(args.output, filename)
                print(f"Processing: {filename}...")
                if process_image(session, in_file, out_file, snap_alpha=args.snap_alpha, keep_largest_component=args.keep_largest_component):
                    print(f"  -> Saved: {out_file}")
                    processed += 1
                else:
                    print(f"  -> Failed to read: {filename}")
                    failed += 1
    else:
        print("Invalid input path.")
        return 2

    print(f"Done: {processed} processed, {failed} failed.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
