import os
import json
import requests

DATA_DIR = "data/raw"
CONFIG_PATH = "config/sources.json"
LOW_DU_THRESHOLD_MB = 33  # límite en MB
EXCLUDE_EXTENSIONS = {".zip", ".xlsx"}

os.makedirs(DATA_DIR, exist_ok=True)

def get_file_extension(url):
    return os.path.splitext(url.split("?")[0])[1].lower()

def is_low_du_file(url):
    ext = get_file_extension(url)
    return ext in EXCLUDE_EXTENSIONS

def get_remote_filesize_mb(url):
    try:
        head = requests.head(url, allow_redirects=True, timeout=5)
        if 'Content-Length' in head.headers:
            size_bytes = int(head.headers['Content-Length'])
            return size_bytes / (1024 * 1024)
    except Exception as e:
        print(f"⚠️ Could not determine size of {url}: {e}")
    return None

def download_file(url, dest_dir):
    filename = os.path.join(dest_dir, url.split("/")[-1])
    if os.path.exists(filename):
        print(f"✔ File already exists: {filename}")
        return

    if is_low_du_file(url):
        size_mb = get_remote_filesize_mb(url)
        if size_mb is not None and size_mb > LOW_DU_THRESHOLD_MB:
            print(f"⏭ Skipped (>{LOW_DU_THRESHOLD_MB}MB): {url} [{size_mb:.1f} MB]")
            return

    response = requests.get(url)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"✅ Downloaded: {filename}")
    else:
        print(f"❌ Failed: {url} (status: {response.status_code})")

def main():
    with open(CONFIG_PATH) as f:
        links = json.load(f)

    for category, urls in links.items():
        for url in urls:
            download_file(url, DATA_DIR)

if __name__ == "__main__":
    main()
