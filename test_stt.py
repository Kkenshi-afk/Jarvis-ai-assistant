import time
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

SR = 16000       # Whisper 16 kHz ses bekler
SURE = 5         # saniye
MODEL = "small"  # tiny < base < small < medium (buyudukce dogru ama yavas)

print(f"Model yukleniyor ({MODEL})... Ilk seferde indirilir, birkac dakika surebilir.")
t0 = time.perf_counter()
model = WhisperModel(MODEL, device="cpu", compute_type="int8")
print(f"Model hazir ({time.perf_counter() - t0:.1f} sn)")

while True:
    input(f"\nEnter'a bas, {SURE} saniye konus (cikmak icin Ctrl+C)... ")
    print("Dinliyorum...")
    rec = sd.rec(int(SURE * SR), samplerate=SR, channels=1, dtype="float32")
    sd.wait()
    audio = rec.flatten()
    print("Ses seviyesi (maks):", round(float(np.abs(audio).max()), 3))

    t1 = time.perf_counter()
    segments, info = model.transcribe(audio, language="tr", vad_filter=True)
    text = " ".join(s.text.strip() for s in segments)
    t2 = time.perf_counter()

    print("Duydum:", text if text else "(bir sey anlasilmadi)")
    print(f"[tanima: {t2 - t1:.2f} sn]")
