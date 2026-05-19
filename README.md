# 📄 CV Analiz Botu

Python ve **Groq API** kullanarak PDF formatındaki CV'leri yapay zeka ile analiz eden bir araç. Hedef pozisyon belirterek özelleştirilmiş geri bildirim alabilirsin.

> 💚 **Tamamen ücretsiz** — [console.groq.com](https://console.groq.com) üzerinden kredi kartı gerekmeden API key alınır.

## ✨ Özellikler

- 📎 **PDF desteği** — Direkt PDF yükle, metin çıkarmaya gerek yok
- 🎯 **Pozisyon odaklı analiz** — Backend, Frontend, Data Science vb. için özel değerlendirme
- 📊 **Puanlama sistemi** — 0-100 arası genel puan ve staj uygunluk puanı
- 💡 **Somut öneriler** — Güçlü yönler, eksikler ve iyileştirme adımları
- 💾 **JSON çıktı** — Sonuçlar otomatik olarak `cv_raporu.json` dosyasına kaydedilir

## 🚀 Kurulum

```bash
# Repoyu klonla
git clone https://github.com/kullanici-adi/cv-analiz-botu.git
cd cv-analiz-botu

# Sanal ortam oluştur (önerilir)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt

# API anahtarını ayarla
cp .env.example .env
# .env dosyasını aç ve GROQ_API_KEY değerini gir
```

## 🔑 Ücretsiz API Anahtarı Alma

1. [console.groq.com](https://console.groq.com) adresine git
2. Hesap oluştur veya giriş yap
3. **"API Keys"** sekmesine tıkla
4. **"Create API Key"** butonuna bas
5. Oluşan key'i `.env` dosyasına yapıştır

```
GROQ_API_KEY=gsk_...
```

> ⚠️ `.env` dosyasını asla GitHub'a commit etme! `.gitignore` bunu zaten engelliyor.

## 📌 Kullanım

```bash
# Genel analiz
python analyzer.py cv.pdf

# Hedef pozisyon belirterek analiz
python analyzer.py cv.pdf "Backend Developer"
python analyzer.py cv.pdf "Data Scientist"
python analyzer.py cv.pdf "Frontend Developer"
```

## 📊 Örnek Çıktı

```
============================================================
           📊 CV ANALİZ RAPORU
           Hedef: Backend Developer
============================================================

🏆 GENEL PUAN: 72/100  [███████░░░]

📝 ÖZET:
   Python ve Django deneyimi olan, 2 yıllık yazılım geliştirme
   tecrübesine sahip bir geliştirici profili...

✅ GÜÇLÜ YÖNLER:
   • Python ve Django framework'ünde sağlam temel
   • 2 farklı staj deneyimi ile pratik iş tecrübesi
   • Açık kaynak projelere katkı (GitHub profili aktif)

⚠️  EKSİKLER:
   • Docker/containerization bilgisi eksik
   • SQL sorgu optimizasyonu hakkında detay yok
   • Test yazma (unit/integration) deneyimi belirtilmemiş

💡 İYİLEŞTİRME ÖNERİLERİ:
   1. Projelere sayısal sonuçlar ekle ("performansı %30 artırdım")
   2. Docker ve Kubernetes temellerini öğren
   3. GitHub profilini CV'de öne çıkar
   4. Her proje için kullanılan teknoloji stack'ini listele

🎯 STAJ UYGUNLUĞU: 78/100  [███████░░░]
   Staj için güçlü bir aday. Temel programlama becerileri yeterli...
============================================================
```

## 🛠️ Teknik Detaylar

- **Model:** `llama-3.3-70b-versatile` (veya tercih ettiğin Groq modeli)
- **PDF işleme:** PyPDF2 veya pdfplumber ile metin çıkarma
- **Çıktı formatı:** Yapılandırılmış JSON (programatik kullanım için uygun)

## 📁 Proje Yapısı

```
cv-analiz-botu/
├── analyzer.py        # Ana analiz motoru
├── requirements.txt   # Python bağımlılıkları
├── .env.example       # API key şablonu
├── .gitignore         # Git dışı dosyalar
└── README.md
```

## 🗺️ Geliştirme Fikirleri

- [ ] Web arayüzü (Streamlit veya FastAPI)
- [ ] Birden fazla CV'yi toplu analiz etme
- [ ] HTML rapor çıktısı
- [ ] İş ilanı URL'si verince o ilana göre analiz
- [ ] LinkedIn profil karşılaştırması

## 📜 Lisans

MIT License — Özgürce kullanabilir ve geliştirebilirsin.
