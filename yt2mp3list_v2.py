import yt_dlp
import os
import time
import random
import csv

INPUT_FILE = "D:/crish/python/mp32text/output/video_links_stlucarz.txt"
OUTPUT_DIR = os.path.join("output", "mp3")
CSV_FILE = os.path.join("output", "metadata.csv")


def rand_delay():
    random.uniform(10, 25)


def format_duration(seconds):
    if seconds is None:
        return ""
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02}:{mins:02}:{secs:02}"


def download_mp3(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(OUTPUT_DIR, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

            # dane
            title = info.get("title", "")
            duration = format_duration(info.get("duration"))
            upload_date = info.get("upload_date", "")
            ext = "mp3"

            # konwersja do mp3
            file_path = ydl.prepare_filename(info)
            mp3_path = os.path.splitext(file_path)[0] + ".mp3"

            # ręczna konwersja (postprocessor)
            ydl_opts_post = {
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'quiet': True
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
        print(f"Błąd przy {url}: {e}")
        return None


def print_progress(current, total, bar_length=40):
    progress = current / total
    filled = int(bar_length * progress)
    bar = "█" * filled + "-" * (bar_length - filled)
    print(f"\r|{bar}| {current}/{total}", end="")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        links = [line.strip() for line in f if line.strip()]

    print(f"Znaleziono {len(links)} linków")

    # CSV nagłówki
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Tytuł", "Link", "Data", "Długość", "Format", "Ścieżka"])

        for i, link in enumerate(links, 1):
            print_progress(i, len(links))

            data = download_mp3(link)

            if data:
                writer.writerow([
                    data["title"],
                    data["url"],
                    data["date"],
                    data["duration"],
                    data["format"],
                    data["path"]
                ])

            if i < len(links):
                time.sleep(rand_delay())

    print("\nGotowe!")


if __name__ == "__main__":
    main()