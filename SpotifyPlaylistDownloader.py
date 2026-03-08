import csv
import subprocess
import os
import re

# --- CONFIGURATION ---
CSV_FILE = "playlist.csv"

COL_SONG = "Nombre de la canción"
COL_ARTIST = "Nombre(s) del artista"
COL_ALBUM = "Nombre del álbum"
COL_DATE = "Fecha de lanzamiento del álbum"

# --- PATH SETUP ---
playlist_name = os.path.splitext(CSV_FILE)[0]
# Works on Windows, macOS, and Linux
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
output_path = os.path.join(desktop, playlist_name)

if not os.path.exists(output_path):
    os.makedirs(output_path)

def sanitize(text):
    return re.sub(r'[\\/*?:"<>|]', "", str(text)).strip()

def run_process():
    if not os.path.exists(CSV_FILE):
        print(f"File not found: {CSV_FILE}")
        return

    with open(CSV_FILE, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        songs = list(reader)

    # Sort by artist name
    songs.sort(key=lambda x: x.get(COL_ARTIST, "").lower())
    
    total = len(songs)
    print(f"Target directory: {output_path}")
    print(f"Processing {total} items...\n")

    for i, row in enumerate(songs, 1):
        name = row.get(COL_SONG)
        artist = row.get(COL_ARTIST)
        album = row.get(COL_ALBUM, "Unknown")
        date = row.get(COL_DATE, "")
        
        if not name or not artist:
            continue

        primary_artist = artist.split(',')[0].strip()
        clean_name = sanitize(name)
        clean_artist = sanitize(primary_artist)
        
        filename = f"{clean_artist} - {clean_name}.mp3"
        filepath = os.path.join(output_path, filename)
        
        if os.path.exists(filepath):
            print(f"[{i}/{total}] Skipping (exists): {filename}")
            continue

        search_query = f"{name} {primary_artist}"
        print(f"[{i}/{total}] Downloading: {filename}")

        cmd = [
            "yt-dlp",
            "--extract-audio",
            "--audio-format", "mp3",
            "--audio-quality", "0",
            "--output", os.path.join(output_path, f"{clean_artist} - {clean_name}.%(ext)s"),
            "--no-playlist",
            "--add-metadata",
            "--metadata-from-title", f"{clean_artist} - {clean_name}",
            "--postprocessor-args", 
            f"ffmpeg:-metadata title=\"{name}\" -metadata artist=\"{artist}\" -metadata album=\"{album}\" -metadata date=\"{date}\"",
            f"ytsearch1:{search_query}"
        ]
        
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        except subprocess.CalledProcessError:
            print(f"Failed to download: {filename}")

    print(f"\nFinished. Files saved to: {output_path}")

if __name__ == "__main__":
    run_process()