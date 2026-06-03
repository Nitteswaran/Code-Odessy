# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 187: The Image Downloader
# MODULE: Web Lab | TOPIC: requests, Binary Files, Streaming
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your content pipeline needs to pull hundreds of product images overnight.
# Loading a 50 MB image entirely into RAM before writing it is wasteful and
# slow. Streaming downloads read the file in small chunks — your memory stays
# flat no matter how big the file, and you get a progress indicator for free.
#
# 🎯 YOUR MISSION:
# 1) requests.get(url, stream=True) — don't load the whole file at once
# 2) Write in chunks: for chunk in r.iter_content(chunk_size=8192): f.write(chunk)
# 3) Check the Content-Type header — only save if it's an image (starts with "image/")
# 4) Batch: list of 4 image URLs, download each to /tmp/
# 5) Print the download size in KB after each file
# 6) Handle connection errors gracefully — skip bad URLs, continue the batch
#
# 💡 HINT: The filename can be extracted from the URL with url.split("/")[-1].
#          Use "wb" (write-binary) mode when opening the output file.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
import requests
import os

CHUNK_SIZE = 8192   # 8 KB per chunk
DOWNLOAD_DIR = "/tmp/image_downloader"

# A mix of real small images (via picsum.photos) and one bad URL to test error handling
IMAGE_URLS = [
    "https://picsum.photos/seed/cat/400/300",
    "https://picsum.photos/seed/dog/400/300",
    "https://picsum.photos/seed/sky/600/400",
    "https://this-url-does-not-exist.example.com/broken.jpg",   # intentional failure
]

def is_image(content_type: str) -> bool:
    """Return True if Content-Type header indicates an image."""
    return content_type.split(";")[0].strip().startswith("image/")

def filename_from_url(url: str, index: int) -> str:
    """
    Extract a filename from the URL.
    Falls back to image_{index}.jpg if URL doesn't end with a known extension.
    """
    name = url.split("/")[-1].split("?")[0]
    if "." not in name:
        name = f"image_{index}.jpg"
    return name

def download_image(url: str, dest_dir: str, index: int) -> bool:
    """
    Stream-download a single image to dest_dir.
    Returns True on success, False on any failure.
    """
    try:
        r = requests.get(url, stream=True, timeout=15)
        r.raise_for_status()

        content_type = r.headers.get("Content-Type", "")
        if not is_image(content_type):
            print(f"  ⚠️  Skipping — Content-Type is '{content_type}', not an image.")
            return False

        filename = filename_from_url(url, index)
        filepath = os.path.join(dest_dir, filename)

        bytes_written = 0
        with open(filepath, "wb") as f:
            for chunk in r.iter_content(chunk_size=CHUNK_SIZE):
                if chunk:   # filter out keep-alive empty chunks
                    f.write(chunk)
                    bytes_written += len(chunk)

        size_kb = bytes_written / 1024
        print(f"  ✅ Saved: {filename}  ({size_kb:.1f} KB)")
        return True

    except requests.exceptions.ConnectionError:
        print(f"  ❌ Connection error — could not reach {url[:60]}")
        return False
    except requests.exceptions.Timeout:
        print(f"  ❌ Timed out downloading {url[:60]}")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"  ❌ HTTP error {e.response.status_code} for {url[:60]}")
        return False
    except OSError as e:
        print(f"  ❌ File write error: {e}")
        return False

# --- Main ---
print("🖼️  IMAGE DOWNLOADER")
print(f"{'─' * 50}")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
print(f"Download directory: {DOWNLOAD_DIR}\n")

succeeded = 0
failed    = 0

for i, url in enumerate(IMAGE_URLS, 1):
    print(f"[{i}/{len(IMAGE_URLS)}] {url[:60]}...")
    if download_image(url, DOWNLOAD_DIR, i):
        succeeded += 1
    else:
        failed += 1

print(f"\n{'─' * 50}")
print(f"📊 Results: {succeeded} downloaded, {failed} failed")
print(f"📁 Files saved to: {DOWNLOAD_DIR}")
print("✅ Batch complete.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ stream=True — prevents loading the entire file into RAM
# ✅ iter_content(chunk_size) — iterate over response body in fixed-size pieces
# ✅ Content-Type check — verify the server is actually sending an image
# ✅ "wb" mode — binary write for non-text files (images, PDFs, ZIPs)
#
# 🔗 BUILDS ON: Exercise 181 (response headers), Exercise 186 (error handling)
# 🚀 NEXT: Exercise 188 — The API Auth Header
