import requests
import os
from urllib.parse import urlparse
from hashlib import md5

def get_filename_from_url(url):
    """Extract filename from URL or generate one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or '.' not in filename:
        # Generate a unique name if filename is not present
        filename = f"image_{md5(url.encode()).hexdigest()}.jpg"
    return filename

def download_image(url, save_dir, downloaded_hashes):
    """Download a single image from the URL."""
    try:
        # Send GET request with headers
        headers = {'User-Agent': 'Ubuntu Image Fetcher/1.0'}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()  # Handle HTTP errors

        # Check content type
        if 'image' not in response.headers.get('Content-Type', ''):
            print(f"✗ Skipped: URL does not point to an image - {url}")
            return

        # Prevent duplicate downloads by hashing content
        image_hash = md5(response.content).hexdigest()
        if image_hash in downloaded_hashes:
            print(f"✗ Skipped duplicate image: {url}")
            return
        downloaded_hashes.add(image_hash)

        # Save image
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory for images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Track downloaded image hashes to prevent duplicates
    downloaded_hashes = set()

    # Get multiple URLs from the user
    urls_input = input("Please enter image URLs (comma-separated if multiple): ")
    urls = [url.strip() for url in urls_input.split(',') if url.strip()]

    # Download each image
    for url in urls:
        download_image(url, save_dir, downloaded_hashes)

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
