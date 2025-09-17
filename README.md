# Ubuntu Image Fetcher

"I am because we are" - Ubuntu Philosophy

A Python tool for mindfully collecting images from the web, built with the Ubuntu philosophy of community, respect, sharing, and practicality.

## Features

### Basic Version
Download images from URLs
Automatic directory creation
Graceful error handling
Filename extraction and generation
Proper binary file handling

### Enhanced Version
**Multiple URL Support**: Process multiple images in batch
**Security Precautions**: URL validation, file size limits, content type checking
**Duplicate Prevention**: SHA-256 hashing to avoid downloading duplicates
**Header Validation**: Check HTTP headers before downloading
**Metadata Tracking**: Keep track of downloaded files
**Safe Filename Generation**: Sanitize filenames and handle conflicts

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/Ubuntu_Requests.git
cd Ubuntu_Requests
```

2. Install required dependencies:
```bash
pip install requests
```

## Usage

### Basic Mode
```bash
python ubuntu_image_fetcher.py
```

### Enhanced Mode
```bash
python ubuntu_image_fetcher_enhanced.py
```

## Security Features

The enhanced version implements several security measures:

1. **URL Validation**: Only allows HTTP/HTTPS URLs, blocks local network addresses
2. **File Size Limits**: Maximum 50MB per file
3. **Content Type Checking**: Only allows image content types
4. **Header Validation**: Checks HTTP headers before downloading
5. **Safe File Handling**: Proper binary mode, sanitized filenames

## File Structure

```
Ubuntu_Requests/
├── ubuntu_image_fetcher.py          # Basic version
├── ubuntu_image_fetcher_enhanced.py # Enhanced version
├── README.md                        # This file
├── requirements.txt                 # Dependencies
└── Fetched_Images/                  # Created automatically
    ├── .metadata.json              # Tracking file (enhanced mode)
    └── [downloaded images]
```

## Example Output

### Basic Mode
```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URL: https://example.com/ubuntu-wallpaper.jpg
Connecting to the community...
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg
✓ File size: 245,632 bytes

Connection strengthened. Community enriched.
```

### Enhanced Mode
```
Welcome to the Ubuntu Image Fetcher - Enhanced Edition
A tool for mindfully collecting images from the web
Enhanced with security, duplicate prevention, and batch processing

Enter image URLs (one per line, empty line to finish):
URL: https://example.com/image1.jpg
URL: https://example.com/image2.png
URL: 

 Connecting to the global community...
 Processing 2 URL(s)...

[1/2] Processing: https://example.com/image1.jpg
 Checking: https://example.com/image1.jpg
✓ Successfully fetched: image1.jpg
✓ Image saved to: Fetched_Images/image1.jpg
✓ File size: 156,742 bytes
✓ Content type: image/jpeg

[2/2] Processing: https://example.com/image2.png
 Checking: https://example.com/image2.png
✓ Successfully fetched: image2.png
✓ Image saved to: Fetched_Images/image2.png
✓ File size: 89,234 bytes
✓ Content type: image/png

==================================================
✓ Successfully downloaded: 2/2 images
 Images saved in: /path/to/Ubuntu_Requests/Fetched_Images

 Connection strengthened. Community enriched.
   Ubuntu wisdom: 'I am because we are'
```

## Challenge Solutions

### 1. Multiple URLs
The enhanced version supports batch processing of multiple URLs with a simple command-line interface.

### 2. Security Precautions
- URL safety validation (no local networks)
- File size limits (50MB max)
- Content type validation (images only)
- Proper error handling
- HEAD requests to check before downloading

### 3. Duplicate Prevention
Uses SHA-256 hashing to detect and skip duplicate images, maintaining a metadata file.

### 4. HTTP Header Validation
- Content-Type checking
- Content-Length validation
- Content-Disposition warnings
- MIME type detection for filename generation

## Ubuntu Principles Implementation

1. **Community**: Connects to the global web community
2. **Respect**: Handles errors gracefully, validates before downloading
3. **Sharing**: Organizes images for easy sharing and reuse
4. **Practicality**: Creates a useful tool with real-world applications

## Dependencies

- Python 3.6+
- requests
- Standard library modules: os, hashlib, json, urllib.parse, pathlib, mimetypes

## Contributing

Contributions are welcome! Please follow the Ubuntu philosophy of community collaboration.

## License

This project is created for educational purposes as part of a Python libraries assignment.

---

*"Ubuntu wisdom: 'I am because we are'"* 🌍
