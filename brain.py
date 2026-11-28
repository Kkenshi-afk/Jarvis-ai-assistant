import os
import time
from google import genai
from google.genai import types, errors

import config

_client = None
_history = []   # [("user", metin), ("model", metin), ...] sadece yazi


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client(
            api_key=os.environ["GEMINI_API_KEY"],
            http_options=types.HttpOptions(timeout=config.API_TIMEOUT_SEC * 1000),
        )
    return _client


def reset_history():
    _history.clear()


def ask(question, image_bytes=None):
    """Soruyu (ve varsa kareyi) Gemini'ye sorar. (cevap, sure) dondurur.
    Zaman asiminda ya da hata olursa istisna firlatir."""
    contents = []
    for role, text in _history[-config.HISTORY_TURNS * 2:]:
        contents.append(types.Content(role=role, parts=[types.Part.from_text(text=text)]))

    parts = []
    if image_bytes:
        parts.append(types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"))
    parts.append(types.Part.from_text(text=question))
    contents.append(types.Content(role="user", parts=parts))

    t0 = time.perf_counter()
    resp = None
    last_err = None
    for model in [config.MODEL] + config.FALLBACK_MODELS:
        for attempt in range(config.RETRIES):
            try:
                resp = _get_client().models.generate_content(
                    model=model,
                    contents=contents,
                    config=types.GenerateContentConfig(system_instruction=config.SYSTEM_PROMPT),
                )
                break
            except (errors.ServerError, errors.ClientError) as e:
                last_err = e
                if getattr(e, "code", None) not in (429, 500, 503, 504):
                    raise
                print(f"[uyari] {model}: {e.code}, tekrar deneniyor ({attempt + 1}/{config.RETRIES})", flush=True)
                time.sleep(2 * (attempt + 1))
        if resp is not None:
            break
    if resp is None:
        raise last_err
    elapsed = time.perf_counter() - t0

    text = (resp.text or "").strip()
    if not text:
        text = "Bir cevap uretemedim, tekrar sorar misin?"

    _history.append(("user", question))
    _history.append(("model", text))
    return text, elapsed
