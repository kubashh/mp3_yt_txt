import subprocess
import shutil
import json
import os

def linksFromYTChanel(channel_url: str, output_file: str) -> list[str]:
    if shutil.which("yt-dlp") is None:
        print("yt-dlp not found. You need to install yt-dlp cli!")
        exit(1)

    print(f"Fetching links from {channel_url} YT channel...")    

    # Uruchom yt-dlp i pobierz JSON
    result = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", channel_url],
        capture_output=True,
        text=True
    )


    # Sprawdź czy się udało
    data = json.loads(result.stdout)

    video_urls = []

    # Wyciągnij ID i zbuduj pełne linki
    for entry in data.get("entries", []):
        if entry:
            video_id = entry.get("id")
            if video_id:
                url = f"https://www.youtube.com/watch?v={video_id}"
                video_urls.append(url)

    # Zapisz do pliku
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w", encoding="utf-8",) as f:
        for url in video_urls:
            f.write(url + "\n")

    print(f"Zapisano {len(video_urls)} linków do {output_file}")

    return video_urls
