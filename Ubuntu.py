

import requests
import os
import hashlib
import json
from urllib.parse import urlparse
from pathlib import Path
import mimetypes

class UbuntuImageFetcher:
    def __init__(self):
        self.base_dir = "Fetched_Images"
        self.metadata_file = os.path.join(self.base_dir, ".metadata.json")
        self.downloaded_hashes = self.load_metadata()
        
        # Security settings
        self.max_file_size = 50 * 1024 * 1024  # 50MB limit
        self.allowed_content_types = [
            'image/jpeg', 'image/jpg', 'image/png', 
            'image/gif', 'image/webp', 'image/bmp'
        ]
        self.timeout = 15
        
    def load_metadata(self):
        """Load metadata about previously downloaded images"""
        try:
            if os.path.exists(self.metadata_file):
                with open(self.metadata_file, 'r') as f:
                    data = json.load(f)
                    return set(data.get('hashes', []))
        except:
            pass
        return set()
    
    def save_metadata(self):
        """Save metadata about downloaded images"""
        try:
            os.makedirs(self.base_dir, exist_ok=True)
            with open(self.metadata_file, 'w') as f:
                json.dump({'hashes': list(self.downloaded_hashes)}, f)
        except Exception as e:
            print(f"Warning: Could not save metadata: {e}")
    
    def calculate_hash(self, content):
        """Calculate SHA-256 hash of content"""
        return hashlib.sha256(content).hexdigest()
    
    def is_safe_url(self, url):
        """Basic URL safety checks"""
        parsed = urlparse(url)
        
        # Check for valid scheme
        if parsed.scheme not in ['http', 'https']:
            return False, "Only HTTP and HTTPS URLs are allowed"
        
        # Check for suspicious patterns
        suspicious_patterns = ['localhost', '127.0.0.1', '0.0.0.0', '10.', '192.168.']
        if any(pattern in url.lower() for pattern in suspicious_patterns):
            return False, "Local network URLs are not allowed for security"
        
        return True, "URL appears safe"
    
    def validate_headers(self, response):
        """Validate HTTP headers before downloading"""
        headers = response.headers
        
        # Check content type
        content_type = headers.get('content-type', '').lower()
        if not any(allowed in content_type for allowed in self.allowed_content_types):
            return False, f"Unsupported content type: {content_type}"
        
        # Check content length
        content_length = headers.get('content-length')
        if content_length and int(content_length) > self.max_file_size:
            return False, f"File too large: {content_length} bytes"
        
        # Check for suspicious headers
        if 'attachment' in headers.get('content-disposition', '').lower():
            print("⚠ Warning: Server wants to download as attachment")
        
        return True, "Headers validation passed"
    
    def generate_filename(self, url, response):
        """Generate appropriate filename from URL and response"""
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename, generate one
        if not filename or '.' not in filename:
            content_type = response.headers.get('content-type', '')
            extension = mimetypes.guess_extension(content_type.split(';')[0])
            if not extension:
                extension = '.jpg'  # Default
            filename = f"image_{hash(url) % 10000:04d}{extension}"
        
        # Sanitize filename
        filename = "".join(c for c in filename if c.isalnum() or c in '.-_')
        
        return filename
    
    def fetch_image(self, url):
        """Fetch a single image with all safety checks"""
        try:
            # Safety check for URL
            is_safe, safety_msg = self.is_safe_url(url)
            if not is_safe:
                print(f"✗ {url}: {safety_msg}")
                return False
            
            # Create directory if it doesn't exist
            os.makedirs(self.base_dir, exist_ok=True)
            
            # Fetch with proper headers
            headers = {
                'User-Agent': 'Ubuntu-Image-Fetcher/2.0 (Educational Purpose)',
                'Accept': 'image/*,*/*;q=0.8'
            }
            
            print(f"🔍 Checking: {url}")
            
            # First, do a HEAD request to check headers
            try:
                head_response = requests.head(url, timeout=self.timeout, headers=headers, allow_redirects=True)
                head_response.raise_for_status()
                
                is_valid, validation_msg = self.validate_headers(head_response)
                if not is_valid:
                    print(f"✗ {validation_msg}")
                    return False
                    
            except requests.exceptions.RequestException:
                print("⚠ HEAD request failed, proceeding with GET...")
            
            # Now fetch the actual content
            response = requests.get(url, timeout=self.timeout, headers=headers, stream=True)
            response.raise_for_status()
            
            # Validate headers from GET response
            is_valid, validation_msg = self.validate_headers(response)
            if not is_valid:
                print(f"✗ {validation_msg}")
                return False
            
            # Download content in chunks to check size
            content = b""
            downloaded_size = 0
            
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    downloaded_size += len(chunk)
                    if downloaded_size > self.max_file_size:
                        print(f"✗ File too large (>{self.max_file_size} bytes)")
                        return False
                    content += chunk
            
            # Check for duplicates
            content_hash = self.calculate_hash(content)
            if content_hash in self.downloaded_hashes:
                print(f"⚠ Duplicate image detected, skipping: {url}")
                return False
            
            # Generate filename and save
            filename = self.generate_filename(url, response)
            filepath = os.path.join(self.base_dir, filename)
            
            # Handle filename conflicts
            counter = 1
            original_filepath = filepath
            while os.path.exists(filepath):
                name, ext = os.path.splitext(original_filepath)
                filepath = f"{name}_{counter}{ext}"
                counter += 1
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Update metadata
            self.downloaded_hashes.add(content_hash)
            self.save_metadata()
            
            # Success messages
            print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
            print(f"✓ Image saved to: {filepath}")
            print(f"✓ File size: {len(content):,} bytes")
            print(f"✓ Content type: {response.headers.get('content-type', 'Unknown')}")
            
            return True
            
        except requests.exceptions.Timeout:
            print(f"✗ Connection timeout for {url}")
        except requests.exceptions.ConnectionError:
            print(f"✗ Connection error for {url}")
        except requests.exceptions.HTTPError as e:
            print(f"✗ HTTP error for {url}: {e}")
        except requests.exceptions.RequestException as e:
            print(f"✗ Network error for {url}: {e}")
        except PermissionError:
            print(f"✗ Permission error: Cannot write to {self.base_dir}")
        except Exception as e:
            print(f"✗ Unexpected error for {url}: {e}")
        
        return False
    
    def run(self):
        """Main program loop"""
        print("Welcome to the Ubuntu Image Fetcher - Enhanced Edition")
        print("A tool for mindfully collecting images from the web")
        print("Enhanced with security, duplicate prevention, and batch processing\n")
        
        print("Enter image URLs (one per line, empty line to finish):")
        urls = []
        
        while True:
            url = input("URL: ").strip()
            if not url:
                break
            urls.append(url)
        
        if not urls:
            print("No URLs provided. Ubuntu wisdom: 'Sharing is caring, but first we must have something to share.'")
            return
        
        print(f"\n🌍 Connecting to the global community...")
        print(f"📋 Processing {len(urls)} URL(s)...\n")
        
        successful = 0
        for i, url in enumerate(urls, 1):
            print(f"[{i}/{len(urls)}] Processing: {url}")
            if self.fetch_image(url):
                successful += 1
            print()  # Empty line for readability
        
        # Final summary
        print("=" * 50)
        print(f"✓ Successfully downloaded: {successful}/{len(urls)} images")
        print(f"📁 Images saved in: {os.path.abspath(self.base_dir)}")
        print("\n🌟 Connection strengthened. Community enriched.")
        print("   Ubuntu wisdom: 'I am because we are'")

def main():
    """Entry point for single URL mode (backward compatibility)"""
    fetcher = UbuntuImageFetcher()
    
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    url = input("Please enter the image URL: ").strip()
    if url:
        fetcher.fetch_image(url)

if __name__ == "__main__":
    # Check if user wants enhanced mode
    print("Ubuntu Image Fetcher")
    print("1. Single URL mode (original)")
    print("2. Enhanced mode (multiple URLs, security features)")
    
    choice = input("\nSelect mode (1 or 2): ").strip()
    
    if choice == "2":
        fetcher = UbuntuImageFetcher()
        fetcher.run()
    else:
        main()