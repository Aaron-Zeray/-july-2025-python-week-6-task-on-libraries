# Ubuntu Image Fetcher

![Ubuntu](https://commons.wikimedia.org/wiki/File:Ubuntu-logo-2022.svg)

**_"I am because we are"_ – Ubuntu Philosophy**

A mindful Python tool to fetch, organize, and share images from the web, respecting community resources.

---

## 🚀 Features

- Fetch single or multiple image URLs.
- Automatically create `Fetched_Images` folder.
- Prevent duplicate downloads using image content hashes.
- Handle network errors and invalid URLs gracefully.
- Supports common image formats: JPEG, PNG, GIF, WebP, BMP, TIFF.
- Adds `User-Agent` headers to requests to be respectful to servers.

---

## 💻 Installation

````bash
git clone https://github.com/yourusername/Ubuntu_Requests.git
cd Ubuntu_Requests
pip install requests

## 📝 Usage
```bash
python ubuntu_image_fetcher.py
````

##Example Inputs:

- `Please enter image URLs (comma-separated if multiple):`

## User Input like:

```bash
https://imageio.forbes.com/specials-images/imageserve/61d52d4e3a76ed81ac034ea8/The-10-Tech-Trends-That-Will-Transform-Our-World/960x0.jpg?height=399&width=711&fit=bounds
```

## Sample Output:

```pgsql
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg

Connection strengthened. Community enriched.
```

All images are saved in the Fetched_Images directory.

## 🌐 Ubuntu Principles

- Community: Connects to the global web to access shared resources.
- Respect: Gracefully handles errors and avoids overwriting files.
- Sharing: Organizes images for easy access and sharing.
- Practicality: Creates a useful, real-world tool.
  `"A person is a person through other persons." – Ubuntu`

## ⚠️ Precautions

- Download only from trusted sources.
- Check Content-Type before saving.
- Skip duplicates automatically.
- Avoid very large files.

## 📂 Supported Formats

- JPEG / JPG .jpg, .jpeg
- PNG .png
- GIF .gif
- WebP .webp
- BMP .bmp
- TIFF .tif, .tiff

## 🛠 Contributing

Open to improvements, new features, and bug reports via GitHub Issues or Pull Requests.

📄 License
MIT License – Open Source.
