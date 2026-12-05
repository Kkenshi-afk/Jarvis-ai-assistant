# Ayarlar tek yerde. Bir sey degisirse sadece burayi duzelt.

# --- Asistan adi ---
ASSISTANT_NAME = "Robin"

# --- Model ---
MODEL = "gemini-flash-lite-latest"   # Model adi eskirse list_models.py ile guncelini bul

# --- Kamera ---
CAMERA_INDEX = 0             # Yanlis kamera acilirsa 1 yap
WARMUP_FRAMES = 10           # Ilk karanlik kareleri atlamak icin
FRAME_WIDTH = 640            # Gemini'ye gonderilecek karenin genisligi (px)
JPEG_QUALITY = 85            # 1-100, dusuk = kucuk dosya

# --- Asistan kisiligi ---
USER_TITLE = "Efendi Cagri"   # Robin sana bu sekilde hitap eder (bos birak: hitap yok)

SYSTEM_PROMPT = (
    f"Sen {ASSISTANT_NAME} adli bir gorsel asistansin. "
    "Kullanicinin kamerasindan gelen goruntuye bakarak Turkce cevap ver. "
    "Cevabin sesli okunacak: tek bir kisa cumle yaz, madde isareti, "
    "emoji, yildiz ya da baska ozel isaret kullanma. "
    "Goruntude olmayan seyi uydurma, emin degilsen bunu soyle. "
    + (f"Kullaniciya ara sira '{USER_TITLE}' diye hitap et. " if USER_TITLE else "")
)

# --- Ses ---
VOICE = "tr-TR-EmelNeural"   # Kadin ses icin: tr-TR-EmelNeural
STT_MODEL = "small"           # Konusma tanima modeli: tiny < base < small < medium

# --- Ses kaydi ve tanima ---
SAMPLE_RATE = 16000          # Whisper 16 kHz bekler
STT_LANGUAGE = "tr"          # Tanima dili

# --- Konusma gecmisi ---
HISTORY_TURNS = 4            # Hatirlanacak son soru-cevap sayisi

# --- Ag ---
API_TIMEOUT_SEC = 25         # Gemini 30 sn icinde cevap vermezse hata ver

# --- Yogunluk durumunda tekrar deneme ---
RETRIES = 2                  # 503/429 gelirse kac kez denenecek
FALLBACK_MODELS = ["gemini-3-flash-preview"]         # Ana model yogunsa denenecek yedek modeller

# --- Tanima ipucu (isimleri dogru duymasi icin) ---
STT_HINT = "Robin, Efendi Çağrı"
