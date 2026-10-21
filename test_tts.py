import asyncio
import time
import edge_tts

VOICE = "tr-TR-EmelNeural"   # Erkek ses icin: tr-TR-AhmetNeural
TEXT = "Merhaba, ben Robin. Kameranda bir telefon goruyorum."


async def main():
    t0 = time.perf_counter()
    await edge_tts.Communicate(TEXT, VOICE).save("tts_test.mp3")
    print(f"[seslendirme: {time.perf_counter() - t0:.2f} sn]")


asyncio.run(main())
