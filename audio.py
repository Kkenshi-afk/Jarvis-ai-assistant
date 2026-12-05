import time
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

import config

_model = None


def get_model():
    """Whisper modelini ilk cagrida yukler, sonra ayni modeli kullanir."""
    global _model
    if _model is None:
        _model = WhisperModel(config.STT_MODEL, device="cpu", compute_type="int8")
    return _model


def record_until_enter():
    """Enter ile kaydi baslat, Enter ile bitir. float32 ses dizisi dondurur."""
    chunks = []

    def callback(indata, frames, time_info, status):
        chunks.append(indata.copy())

    input("Konusmak icin Enter'a bas...")
    with sd.InputStream(samplerate=config.SAMPLE_RATE, channels=1,
                        dtype="float32", callback=callback):
        input("Dinliyorum... bitirince Enter'a bas.")

    if not chunks:
        return np.zeros(0, dtype="float32")
    return np.concatenate(chunks).flatten()


def transcribe(audio):
    """Sesi yaziya cevirir. (metin, sure) dondurur."""
    if len(audio) < config.SAMPLE_RATE * 0.3:   # 0.3 sn'den kisaysa bos say
        return "", 0.0
    t0 = time.perf_counter()
    segments, _ = get_model().transcribe(
        audio, language=config.STT_LANGUAGE, vad_filter=True,
        initial_prompt=config.STT_HINT,
    )
    text = " ".join(s.text.strip() for s in segments)
    return text, time.perf_counter() - t0


if __name__ == "__main__":
    # Tek basina test: python audio.py
    print("Model yukleniyor...")
    t0 = time.perf_counter()
    get_model()
    print(f"Model hazir ({time.perf_counter() - t0:.1f} sn). Cikmak icin Ctrl+C.")
    while True:
        audio = record_until_enter()
        text, sure = transcribe(audio)
        print("Duydum:", text if text else "(bir sey anlasilmadi)")
        print(f"[kayit: {len(audio) / config.SAMPLE_RATE:.1f} sn | tanima: {sure:.2f} sn]\n")
