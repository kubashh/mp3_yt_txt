import whisper
import os


def mp3_to_text(mp3_path, output_txt="transkrypcja.txt", model_name="large"):
    """
    Konwertuje plik MP3 na tekst przy użyciu modelu Whisper.

    :param mp3_path: ścieżka do pliku MP3
    :param output_txt: ścieżka do pliku wynikowego .txt
    :param model_name: 'tiny', 'base', 'small', 'medium', 'large' – większe = dokładniejsze
    """

    if not os.path.exists(mp3_path):
        raise FileNotFoundError(f"Nie znaleziono pliku: {mp3_path}")

    print("Ładowanie modelu Whisper...")
    model = whisper.load_model(model_name)

    print(f"Przetwarzanie pliku: {mp3_path}")
    result = model.transcribe(mp3_path, verbose=True, language="pl")

    print("Zapisywanie transkrypcji...")
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(result["text"])

    print(f"✅ Transkrypcja zakończona! Zapisano do pliku: {output_txt}")


# 🔹 PRZYKŁAD UŻYCIA
if __name__ == "__main__":
    mp3_to_text(
        r"D:\crish\python\mp32text\Piątek II tygodnia Okresu Wielkanocnego - Kraków, 17 kwietnia 2026 r..mp3",
        r"D:\crish\python\mp32text\Piątek II tygodnia Okresu Wielkanocnego - Kraków, 17 kwietnia 2026 r._large_model.txt",
        model_name="large"
    )