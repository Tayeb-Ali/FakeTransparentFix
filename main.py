import os
import cv2
import numpy as np
import onnxruntime as ort
import argparse
import urllib.request
import sys

MODEL_URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx"
MODEL_PATH = "u2net.onnx"

def download_model():
    if not os.path.exists(MODEL_PATH):
        print(f"Downloading U2Net model to {MODEL_PATH}...")
        try:
            urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
            print("Download complete!")
        except Exception as e:
            print(f"Error downloading model: {e}")
            sys.exit(1)

def load_model():
    download_model()
    print("Loading ONNX model...")
    # Suppress warnings
    options = ort.SessionOptions()
    options.log_severity_level = 3
    return ort.InferenceSession(MODEL_PATH, options)

def process_image(session, img_path, out_path):
    img = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False
    
    # If image already has alpha channel, we might want to drop it for the mask prediction
    if len(img.shape) == 3 and img.shape[2] == 4:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGRA@BGR)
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
    mask = (mask - mask.min()) / (mask.max() - mask.min())
    mask = (mask * 255).astype(np.uint8)
    mask = cv2.resize(mask, (w, h))
    
    # Merge
    b, g, r = cv2.split(original_img)
    rgba = [b, g, r, mask]
    result_img = cv2.merge(rgba)
    
    cv2.imwrite(out_path, result_img)
    return True

def main():
    parser = argparse.ArgumentParser(description="FakeTransparentFix - Remove fake checkerboard transparency accurately.")
    parser.add_argument("-i", "--input", required=True, help="Input directory containing images or path to a single image.")
    parser.add_argument("-o", "--output", default="output", help="Output directory to save processed images (default: 'output').")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.output):
        os.makedirs(args.output)
        
    session = load_model()
    
    if os.path.isfile(args.input):
        out_file = os.path.join(args.output, os.path.basename(args.input))
        print(f"Processing: {args.input}")
        if process_image(session, args.input, out_file):
            print(f"Success! Saved to {out_file}")
    elif os.path.isdir(args.input):
        valid_exts = ('.png', '.jpg', '.jpeg', '.webp')
        for filename in os.listdir(args.input):
            if filename.lower().endswith(valid_exts):
                in_file = os.path.join(args.input, filename)
                out_file = os.path.join(args.output, filename)
                print(f"Processing: {filename}...")
                if process_image(session, in_file, out_file):
                    print(f"  -> Saved: {out_file}")
                else:
                    print(f"  -> Failed to read: {filename}")
    else:
        print("Invalid input path.")

if __name__ == "__main__":
    main()
