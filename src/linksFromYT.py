import subprocess
import shutil
import json
import os
import lib.util
from lib.consts import Config

def linksFromYTChanel(config: Config):
    if shutil.which("yt-dlp") is None:
        print("yt-dlp not found. You need to install yt-dlp cli!")
        exit(1)

    print(f"Fetching links from {config.channel} YT channel...")    

    # Run yt-dlp and download JSON
    result = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", config.channel],
        capture_output=True,
        text=True
    )

    # Parse JSON output
    data = json.loads(result.stdout)
    config.channel_name = data.get("channel", "")

    video_urls = []
    videos = []

    # Get ID and make full liinks
    for entry in data.get("entries", []):
        if entry:
            video_id = entry.get("id")
            video_title = entry.get("title")
            if not video_id or not video_title:
                print(f"Warning: Missing video ID or title for entry: {entry}" \
                      f"Skipping {video_id} entry.")
                continue
            videos.append({
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "title": video_title,
            })
            if video_id:
                url = f"https://www.youtube.com/watch?v={video_id}"
                video_urls.append(url)

    # Save to file
    os.makedirs(os.path.dirname(config.links_path), exist_ok=True)
    with open(config.links_path, "w", encoding="utf-8") as f:
        for url in video_urls:
            f.write(url + "\n")

    lib.util.saveJson(config.fetched_info_path, data)
    lib.util.saveJson(config.fetched_data_path, videos)
    print(f"Saved {len(video_urls)} links to {config.links_path}")

    config.links = video_urls
