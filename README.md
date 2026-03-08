# CSV to MP3 Downloader

A CLI utility to batch download audio from a CSV list. It uses yt-dlp for extraction and FFmpeg for metadata tagging.

## Features
- Parses CSV files for song titles and artist names.
- Automatically injects ID3 tags (Title, Artist, Album, Year).
- Sanitizes filenames for OS compatibility.
- Skips already downloaded files.
- Cross-platform support (Windows, macOS, Linux).

## Dependencies
- **Python 3.x**
- **yt-dlp**: `pip install yt-dlp`
- **FFmpeg**: Must be installed and available in your system PATH.

## Usage
1. Place your playlist CSV in the same directory as the script.
2. Ensure the column headers in the script match your CSV headers.
3. Run the script:
   ```bash
   python downloader.py
4. The files will be saved to a folder on your Desktop named after the CSV file.

## Disclaimer 
This tool is intended for personal use and educational purposes. Ensure you comply with the terms of service of the content provider and local copyright laws.
