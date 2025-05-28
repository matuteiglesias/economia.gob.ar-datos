# scripts/extract_zip.py

import os
import zipfile

RAW_DIR = "data/raw"
EXTRACT_DIR = "data/interim"

os.makedirs(EXTRACT_DIR, exist_ok=True)

def extract_zip_files(directory):
    for file in os.listdir(directory):
        if file.endswith(".zip"):
            zip_path = os.path.join(directory, file)
            print(f"📦 Extracting {zip_path}")


            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(EXTRACT_DIR)
            except zipfile.BadZipFile:
                print(f"❌ Corrupt zip file: {zip_path}")




def main():
    extract_zip_files(RAW_DIR)

if __name__ == "__main__":
    main()
