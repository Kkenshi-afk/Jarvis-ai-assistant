import asyncio
import os
import time

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame
import edge_tts

import config

OUT_FILE = "tts_out.mp3"
_mixer_ready = False


def _init_mixer():
    global _mixer_ready
    if not _mixer_ready:
        pygame.mixer.init()
        _mixer_ready = True


def synthesize(text):
    """Yaziyi mp3 dosyasina cevirir. Sure (sn) dondurur."""
    t0 = time.perf_counter()
    asyncio.run(edge_tts.Communicate(text, config.VOICE).save(OUT_FILE))
    return time.perf_counter() - t0


def play():
    """mp3'u hoparlorden calar, bitene kadar bekler. Sure (sn) dondurur."""
    _init_mixer()
    t0 = time.perf_counter()
    pygame.mixer.music.load(OUT_FILE)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.05)
    pygame.mixer.music.unload()   # dosyayi serbest birak (Windows kilitler)
    return time.perf_counter() - t0


def stop():
    """Calan sesi aninda durdurur (ileride barge-in icin)."""
    if _mixer_ready:
        pygame.mixer.music.stop()


def speak(text):
    """Yaziyi seslendirir ve calar. (uretim_suresi, calma_suresi) dondurur."""
    if not text.strip():
        return 0.0, 0.0
    t_synth = synthesize(text)
    t_play = play()
    return t_synth, t_play


if __name__ == "__main__":
    # Tek basina test: python speech.py
    print(f"Ses: {config.VOICE}. Cikmak icin bos birak.")
    while True:
        text = input("\nSeslendirilecek metin: ").strip()
        if not text:
            break
        try:
            t_synth, t_play = speak(text)
            print(f"[uretim: {t_synth:.2f} sn | calma: {t_play:.2f} sn]")
        except Exception as e:
            print("HATA:", type(e).__name__)
            print(str(e)[:300])
