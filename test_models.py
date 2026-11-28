import os
import time
from google import genai
from google.genai import types

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options=types.HttpOptions(timeout=15000),
)

adaylar = []
for m in client.models.list():
    if "generateContent" in (m.supported_actions or []) and "flash" in m.name:
        adaylar.append(m.name.replace("models/", ""))

print(f"{len(adaylar)} flash modeli bulundu, ilk 8'i deneniyor...\n", flush=True)

for ad in adaylar[:8]:
    t0 = time.perf_counter()
    try:
        r = client.models.generate_content(model=ad, contents="Merhaba de, tek cumle.")
        print(f"OK    {ad:40} {time.perf_counter() - t0:5.1f} sn", flush=True)
    except Exception as e:
        kod = getattr(e, "code", type(e).__name__)
        print(f"HATA  {ad:40} {time.perf_counter() - t0:5.1f} sn  ({kod})", flush=True)
