import yt_dlp
import os
import time
import random
import csv
from lib.consts import Config


def rand_delay():
    return random.uniform(10, 25)


def format_duration(seconds):
    if seconds is None:
        return ""
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02}:{mins:02}:{secs:02}"


def load_existing_links(config: Config):
    # Wczytaj linki z CSV (kolumna "Link")
    existing = set()

    if not os.path.exists(config.links_path):
        return existing

    with open(config.links_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            link = row.get("Link")
            if link:
                existing.add(link.strip())

    return existing


def download_mp3(url, config: Config):
    ydl_opts = {
        "format": "bestaudio/best", # TODO use quality specified in config
        "outtmpl": os.path.join(config.videos_dir, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

            title = info.get("title", "")
            duration = format_duration(info.get("duration"))
            upload_date = info.get("upload_date", "")
            ext = "mp3"

            file_path = ydl.prepare_filename(info)
            mp3_path = os.path.splitext(file_path)[0] + ".mp3"

            ydl_opts_post = {
                "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }],
                "quiet": True
            }

            with yt_dlp.YoutubeDL(ydl_opts_post) as ydl_post:
                ydl_post.process_info(info)

            return {
                "title": title,
                "url": url,
                "date": upload_date,
                "duration": duration,
                "format": ext,
                "path": mp3_path
            }

    except Exception as e:
        print(f"Error in {url}: {e}")
        return


def print_progress(current, total, bar_length=40):
    progress = current / total
    filled = int(bar_length * progress)
    bar = "█" * filled + "-" * (bar_length - filled)
    print(f"\r|{bar}| {current}/{total}", end="")


def yt2mp3list(config: Config):
    # If no links read it from links
    if len(config.links) == 0:
        pass
    print(f"Audio quality: {config.audio_quality}")

    # Make dir for videos
    os.makedirs(config.videos_dir, exist_ok=True)

    links = config.videos_links

    # Check is header needed
    file_exists = os.path.exists(config.links_path)

    with open(config.links_path, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        if not file_exists:
            writer.writerow(["Tytuł", "Link", "Data", "Długość", "Format", "Ścieżka"])

        processed = 0

        for i, link in enumerate(links, 1):
            print_progress(i, len(links))

            if link in links:
                continue

            data = download_mp3(link, config)

            if data:
                writer.writerow([
                    data["title"],
                    data["url"],
                    data["date"],
                    data["duration"],
                    data["format"],
                    data["path"]
                ])
                processed += 1

            if i < len(links):
                time.sleep(rand_delay())

    print(f"\nAdded {processed} new audios")
    print("Done.")
