import sys
import time

import audio
import speech
import brain
import config
from capture import capture_frame

DRY = "--dry" in sys.argv          # Gemini'siz deneme modu
CIKIS = ("çıkış", "cikis", "kapan")


def turn():
    """Bir tur: konus, tani, kare al, sor, seslendir. False donerse cik."""
    tab = {}

    t0 = time.perf_counter()
    rec = audio.record_until_enter()
    tab["kayit"] = time.perf_counter() - t0

    text, tab["tanima"] = audio.transcribe(rec)
    if not text:
        print("(bir sey anlasilmadi)")
        return True
    print(f"\nSen: {text}")
    if any(k in text.lower() for k in CIKIS):
        speech.speak("Gorusuruz.")
        return False

    t0 = time.perf_counter()
    img = capture_frame()
    tab["kare"] = time.perf_counter() - t0

    try:
        if DRY:
            answer = f"Deneme modu. Su cumleyi duydum: {text}"
            tab["gemini"] = 0.0
        else:
            answer, tab["gemini"] = brain.ask(text, img)
    except Exception as e:
        print("HATA:", type(e).__name__, str(e)[:150])
        answer = "Su an baglanamiyorum, biraz sonra tekrar dene."
        tab["gemini"] = 0.0

    print(f"{config.ASSISTANT_NAME}: {answer}")
    tab["uretim"], tab["calma"] = speech.speak(answer)

    print("\n--- sureler (sn) ---")
    for k, v in tab.items():
        print(f"{k:8} {v:6.2f}")
    ilk_ses = tab["tanima"] + tab["kare"] + tab["gemini"] + tab["uretim"]
    print(f"{'ilk ses':8} {ilk_ses:6.2f}   (konusma bitisinden sese tahmini)\n")
    return True


def main():
    mod = "[DENEME MODU] " if DRY else ""
    print(f"{config.ASSISTANT_NAME} hazir. {mod}Cikmak icin 'cikis' de ya da Ctrl+C.")
    print("Model yukleniyor...")
    audio.get_model()
    while True:
        if not turn():
            break


if __name__ == "__main__":
    main()
