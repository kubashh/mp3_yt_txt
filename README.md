# mp3_yt_txt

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

- ffmpeg

## Dev

Dev command

```sh
sh run.sh -c='https://www.youtube.com/@stlucarz' -q=best
```

## Dependencies

You need have installed yt-dlp latest version

### Setup

```sh
python3 -m venv .venv
source .venv/bin/activate

pip install yt-dlp
```

### For linux debian based

```sh
sudo apt install pipx
pipx ensurepath
pipx install yt-dlp

export PATH="$HOME/.local/bin:$PATH"
```
