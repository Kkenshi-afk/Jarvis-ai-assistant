import sys
import speech

metin = " ".join(sys.argv[1:]).strip()
if not metin:
    raise SystemExit('Kullanim: python say.py "okunacak cumle"')
print(speech.speak(metin))
