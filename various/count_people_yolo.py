import os
import sys
import csv
from ultralytics import YOLO


'''
sudo apt install python3.11-venv
python3 -m venv yoloenv
source yoloenv/bin/activate
pip install --upgrade pip
pip install ultralytics opencv-python
python --version
Python 3.11.2 (Debian GNU/Linux 12 (bookworm))
sudo mount -t fuse.vmhgfs-fuse .host:/ /mnt/hgfs -o allow_other
'''

def is_image_file(filename):
    return filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp"))

def count_people_in_image(model, image_path):
    try:
        results = model(image_path, verbose=False)
        count = 0
        for r in results:
            for c in r.boxes.cls:
                if int(c) == 0:  # COCO class 0 = person
                    count += 1
        return count
    except Exception as e:
        print(f"⚠️ Error processing {image_path}: {e}")
        return 0

def scan_folder(folder_path, model):
    results = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if is_image_file(file):
                image_path = os.path.join(root, file)
                count = count_people_in_image(model, image_path)
                if count:
                    print(f"[✓] {image_path} -> {count} person{'s' if count != 1 else ''}")
                results.append((image_path, count))
    return results

def save_to_csv(results, output_file="people_counts.csv"):
    with open(output_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["image_path", "people_count"])
        writer.writerows(results)
    print(f"\n📄 Results saved to: {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python count_people_yolo_csv.py <folder>")
        sys.exit(1)

    folder = sys.argv[1]
    if not os.path.isdir(folder):
        print(f"Error: '{folder}' is not a valid folder.")
        sys.exit(1)

    print(f"📂 Scanning folder: {folder}")
    print("⏳ Loading YOLOv8 model (first run may take a few seconds)...")
    model = YOLO("yolov8n.pt")  # 'n' = nano model, fastest

    results = scan_folder(folder, model)
    save_to_csv(results)
