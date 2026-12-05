# Acik isler

## Gemini 503/504 (tekrar kontrol edilecek)
- Belirti: `python -u test_diag.py` -> 503 UNAVAILABLE ve 504 DEADLINE_EXCEEDED
- Kod tarafi: kare cekme, zaman asimi ve tekrar deneme calisiyor
- Dogrulanmamis: brain.py konusma gecmisi (Soru 2'nin cevabi hic gelmedi)
- Yapilacak: Gemini donunce `python -u test_diag.py` tekrar calistir
- Yapilacak: list_models.py ile baska model dene, FALLBACK_MODELS'a ekle
- Yapilacak: tekrar deneme listesine 504'u ekle (su an 429, 500, 503)

## Diger
- Erkek ses (Ahmet) calismiyor, Emel kullaniliyor
- Visual Studio'dan calistirma ayari

## Gemini cozumu (cozuldu)
- gemini-3.8-flash 503/504 verdi (yogunluk). Calisan modeller: gemini-3-flash-preview, gemini-flash-lite-latest
- config.py: MODEL=gemini-3-flash-preview, FALLBACK=gemini-flash-lite-latest
- test_diag.py uc testi de OK, konusma gecmisi dogrulandi
- Gemini suresi 2.5-3 sn, Asama 4'te dusurulecek
- "preview" ve "latest" modeller degisebilir, 404 gelirse `python -u test_models.py` ile guncel listeyi kontrol et

## Gemini cozumu (cozuldu)
- gemini-3.8-flash 503/504 verdi (yogunluk). Calisan modeller: gemini-3-flash-preview, gemini-flash-lite-latest
- config.py: MODEL=gemini-3-flash-preview, FALLBACK=gemini-flash-lite-latest
- test_diag.py uc testi de OK, konusma gecmisi dogrulandi
- Gemini suresi 2.5-3 sn, Asama 4'te dusurulecek
- "preview" ve "latest" modeller degisebilir, 404 gelirse `python -u test_models.py` ile guncel listeyi kontrol et

## Gemini cozumu (cozuldu)
- gemini-3.8-flash 503/504 verdi (yogunluk). Calisan modeller: gemini-3-flash-preview, gemini-flash-lite-latest
- config.py: MODEL=gemini-3-flash-preview, FALLBACK=gemini-flash-lite-latest
- test_diag.py uc testi de OK, konusma gecmisi dogrulandi
- "preview" ve "latest" modeller degisebilir, 404 gelirse `python -u test_models.py` ile kontrol et

## Asama 3 bitti
- main.py: kayit, tanima, kare, gemini, seslendirme birlesti, sure tablosu var
- Prompt: kisa cevap, ozel isaret yok, hitap config.py'de USER_TITLE

## Model secimi (test_speed.py, resimli istek)
- gemini-3-flash-preview: 5.7 - 14.8 sn (dalgali, zaman asimina yakin)
- gemini-flash-lite-latest: 4.7 - 5.7 sn (istikrarli)
- Ana model: lite, yedek: 3-flash-preview, zaman asimi 25 sn
- Asama 4'te hedef: streaming, kucuk kare, kamera acik tutma

## Asama 3 bitti (main.py sesli uctan uca calisiyor)
- Sure tablosu (lite): tanima 1.7, kare 1.8, gemini 1.7-3.9, uretim 3.3-3.5, ilk ses 8.7-10.7 sn
- Darbogazlar: seslendirme, kamerayi her turda acmak, Gemini
- Whisper "Robin"i "Ruben" duydu: STT_HINT eklendi
- Prompt tek kisa cumleye indirildi
- Asama 4: kamera acik, cumle cumle seslendirme, streaming, VAD
