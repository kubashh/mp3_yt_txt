import yt_dlp

def download_mp3(url):
    ydl_opts = {
        'format': 'bestaudio/best',  # Wybierz najlepszą jakość dźwięku
        'postprocessors': [{
            'key': 'FFmpegExtractAudio', # Ekstrakcja audio
            'preferredcodec': 'mp3',      # Format wyjściowy
            'preferredquality': '320',    # Jakość (np. 128, 192, 320)
        }],
        'outtmpl': '%(title)s.%(ext)s',  # Nazwa pliku to tytuł filmu
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

# Przykład użycia
#link = "https://www.youtube.com/watch?v=dTu_dSsond4"
link = "https://www.youtube.com/watch?v=18oPSTAMlCk"
download_mp3(link)