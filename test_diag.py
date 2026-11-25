import time
import brain
from capture import capture_frame


def dene(ad, soru, img=None):
    print(f"\n[{ad}] gonderiliyor...", flush=True)
    t0 = time.perf_counter()
    try:
        cevap, sure = brain.ask(soru, img)
        print(f"[{ad}] OK ({sure:.2f} sn): {cevap}", flush=True)
    except Exception as e:
        print(f"[{ad}] HATA ({time.perf_counter() - t0:.1f} sn): {type(e).__name__}", flush=True)
        print(str(e)[:300], flush=True)


dene("1 metin", "Merhaba de, tek cumle.")

print("\nKare cekiliyor...", flush=True)
img = capture_frame()
print(f"Kare hazir: {len(img) // 1024} KB", flush=True)

dene("2 resimli", "Kamerada ne goruyorsun? Kisa cevap ver.", img)
dene("3 gecmis", "Sana az once ne sordum?")
