"""
PIPELINE: YouTube → MP3 → TXT

ETAP 0 (opcjonalny):
- Pobiera wszystkie linki z kanału YouTube
- Zapisuje je do pliku video_links.txt

ETAP 1 (opcjonalny):
- Pobiera MP3 z YouTube
- Pomija pliki, które już istnieją

ETAP 2 (opcjonalny):
- Konwertuje MP3 → TXT (Whisper)
- Pomija już przetworzone pliki

Wymagania:
pip install yt-dlp openai-whisper tqdm
+ ffmpeg
"""

import yt_dlp
import whisper
import os
import time
import random
import subprocess
import json
from tqdm import tqdm

# ===== KONFIGURACJA =====
STEP_0_FETCH_LINKS = False
STEP_1_DOWNLOAD = True
STEP_2_TRANSCRIBE = False

CHANNEL_URL = "https://www.youtube.com/@stlucarz"
LINKS_FILE = os.path.join("output", "video_links_stlucarz.txt")

MP3_DIR = os.path.join("output", "mp3")
TXT_DIR = os.path.join("output", "txt")

MIN_DELAY = 5
MAX_DELAY = 27

WHISPER_MODEL = "large"


# ===== ETAP 0 =====
def fetch_links():
    print("Pobieranie listy linków z kanału...")

    result = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", CHANNEL_URL],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("Błąd:", result.stderr)
        return

    data = json.loads(result.stdout)

    video_urls = []
    for entry in data.get("entries", []):
        if entry:
            video_id = entry.get("id")
            if video_id:
                url = f"https://www.youtube.com/watch?v={video_id}"
                video_urls.append(url)

    os.makedirs(os.path.dirname(LINKS_FILE), exist_ok=True)

    with open(LINKS_FILE, "w", encoding="utf-8") as f:
        for url in video_urls:
            f.write(url + "\n")

    print(f"✅ Zapisano {len(video_urls)} linków")


# ===== ETAP 1 =====
def download_mp3(url):

    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'outtmpl': os.path.join(MP3_DIR, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True,
            # ✅ NEW FORMAT (fix your error)
#        'js_runtimes': {
#            'deno': {}
#


    # 🔥 KLUCZOWE
#        'cookiesfrombrowser': ('chrome', 'Default'),

    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            filename = ydl.prepare_filename(info)
            mp3_path = os.path.splitext(filename)[0] + ".mp3"

            # ⛔ pomijanie istniejących plików
            if os.path.exists(mp3_path):
                return

            ydl.download([url])

    except Exception as e:
        print(f"Błąd przy {url}: {e}")


# ===== ETAP 2 =====
def mp3_to_text(mp3_path, model):
    filename = os.path.splitext(os.path.basename(mp3_path))[0]
    output_txt = os.path.join(TXT_DIR, filename + ".txt")

    # ⛔ pomijanie istniejących TXT
    if os.path.exists(output_txt):
        return

    try:
        result = model.transcribe(mp3_path, language="pl")
        with open(output_txt, "w", encoding="utf-8") as f:
            f.write(result["text"])
    except Exception as e:
        print(f"Błąd transkrypcji {mp3_path}: {e}")


# ===== MAIN =====
def main():
    os.makedirs(MP3_DIR, exist_ok=True)
    os.makedirs(TXT_DIR, exist_ok=True)

    # ===== ETAP 0 =====
    if STEP_0_FETCH_LINKS:
        fetch_links()

    # ===== ETAP 1 =====
    if STEP_1_DOWNLOAD:
        with open(LINKS_FILE, "r", encoding="utf-8") as f:
            links = [line.strip() for line in f if line.strip()]

        print(f"Pobieranie MP3 ({len(links)} linków)...")

        for i, link in enumerate(tqdm(links, desc="MP3"), 1):
            download_mp3(link)

            if i < len(links):
                time.sleep(random.uniform(MIN_DELAY, MAX_DELAY))

    # ===== ETAP 2 =====
    if STEP_2_TRANSCRIBE:
        print("Ładowanie modelu Whisper...")
        model = whisper.load_model(WHISPER_MODEL)

        mp3_files = [f for f in os.listdir(MP3_DIR) if f.endswith(".mp3")]

        print(f"Transkrypcja ({len(mp3_files)} plików)...")

        for mp3_file in tqdm(mp3_files, desc="TXT"):
            mp3_path = os.path.join(MP3_DIR, mp3_file)
            mp3_to_text(mp3_path, model)

    print("✅ DONE")


if __name__ == "__main__":
    main()