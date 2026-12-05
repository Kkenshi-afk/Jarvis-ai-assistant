import os
import sys
import time
from google import genai
from google.genai import types

import config
from capture import capture_frame

modeller = sys.argv[1:] or [config.MODEL] + config.FALLBACK_MODELS
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options=types.HttpOptions(timeout=30000),
)

print("Kare cekiliyor...", flush=True)
img = capture_frame()

for model in modeller:
    sureler = []
    for i in range(3):
        t0 = time.perf_counter()
        try:
            client.models.generate_content(
                model=model,
                contents=[
                    types.Part.from_bytes(data=img, mime_type="image/jpeg"),
                    "Kamerada ne goruyorsun? Tek cumle.",
                ],
            )
            sureler.append(f"{time.perf_counter() - t0:5.1f}")
        except Exception as e:
            sureler.append(f"HATA({getattr(e, 'code', type(e).__name__)})")
    print(f"{model:32} {' | '.join(sureler)}", flush=True)
