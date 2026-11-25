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
