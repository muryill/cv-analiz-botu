"""
CV Analiz Botu - Groq API ile PDF CV analizi
Ucretsiz API key: https://console.groq.com
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

import pdfplumber
from groq import Groq

MODEL = "llama-3.3-70b-versatile"  # Groq'un en iyi ucretsiz modeli

TARGET_ROLES = [
    "Backend Developer",
    "Frontend Developer",
    "Data Scientist",
    "Full-Stack Developer",
    "ML Engineer",
]


def extract_text_from_pdf(pdf_path: str) -> str:
    """PDF'ten metin cikarir."""
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def analyze_cv(pdf_path: str, target_role: str = None) -> dict:
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF bulunamadi: {pdf_path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError("Sadece PDF dosyalari desteklenmektedir.")

    print(f"\n📄 CV yukleniyor: {pdf_path}")
    print("📖 PDF metni okunuyor...")
    cv_text = extract_text_from_pdf(pdf_path)

    if not cv_text:
        raise ValueError("PDF'ten metin cikarilamamadi. Taranmis gorsel PDF olabilir.")

    role_context = f"Hedef pozisyon: {target_role}" if target_role else "Hedef pozisyon belirtilmedi."

    prompt = f"""Asagidaki CV metnini Turkce olarak detaylica analiz et.
{role_context}

CV METNI:
{cv_text}

SADECE asagidaki JSON formatinda yanit ver, baska hicbir sey ekleme, markdown kullanma:

{{
  "genel_puan": <0-100 arasi sayi>,
  "ozet": "<CV'nin 2-3 cumlelik genel ozeti>",
  "guclu_yonler": ["<guclu yon 1>", "<guclu yon 2>", "<guclu yon 3>"],
  "eksikler": ["<eksik 1>", "<eksik 2>", "<eksik 3>"],
  "teknik_beceriler": {{
    "mevcut": ["<beceri1>", "<beceri2>"],
    "eklenmesi_onerilen": ["<beceri1>", "<beceri2>"]
  }},
  "deneyim_analizi": "<Is deneyimlerinin detayli degerlendirmesi>",
  "egitim_analizi": "<Egitim bilgilerinin degerlendirmesi>",
  "iyilestirme_onerileri": ["<oneri 1>", "<oneri 2>", "<oneri 3>", "<oneri 4>"],
  "staj_uygunlugu": {{
    "puan": <0-100>,
    "yorum": "<Staj basvurusu icin degerlendirme>"
  }}
}}"""

    print("🤖 Groq API analiz yapiyor...")
    print("   (Bu islem 5-15 saniye surebilir)\n")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "Sen deneyimli bir IK uzmani ve kariyer kocsusun. Sadece JSON formatinda yanit veriyorsun."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=2048,
    )

    raw_text = response.choices[0].message.content.strip()

    try:
        result = json.loads(raw_text)
    except json.JSONDecodeError:
        cleaned = raw_text.replace("```json", "").replace("```", "").strip()
        result = json.loads(cleaned)

    result["_meta"] = {
        "model": MODEL,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
    }
    return result


def print_report(result: dict, target_role: str = None):
    print("\n" + "=" * 60)
    print("           📊 CV ANALIZ RAPORU")
    if target_role:
        print(f"           Hedef: {target_role}")
    print("=" * 60)

    puan = result.get("genel_puan", 0)
    puan_bar = "█" * (puan // 10) + "░" * (10 - puan // 10)
    print(f"\n🏆 GENEL PUAN: {puan}/100  [{puan_bar}]")
    print(f"\n📝 OZET:\n   {result.get('ozet', '-')}")

    print("\n✅ GUCLU YONLER:")
    for item in result.get("guclu_yonler", []):
        print(f"   • {item}")

    print("\n⚠️  EKSIKLER:")
    for item in result.get("eksikler", []):
        print(f"   • {item}")

    print("\n💻 TEKNIK BECERILER:")
    techs = result.get("teknik_beceriler", {})
    mevcut = techs.get("mevcut", [])
    onerilen = techs.get("eklenmesi_onerilen", [])
    print(f"   Mevcut  : {', '.join(mevcut) if mevcut else '-'}")
    print(f"   Onerilen: {', '.join(onerilen) if onerilen else '-'}")

    print(f"\n🧑‍💼 DENEYIM:\n   {result.get('deneyim_analizi', '-')}")
    print(f"\n🎓 EGITIM:\n   {result.get('egitim_analizi', '-')}")

    print("\n💡 IYILESTIRME ONERILERI:")
    for i, item in enumerate(result.get("iyilestirme_onerileri", []), 1):
        print(f"   {i}. {item}")

    staj = result.get("staj_uygunlugu", {})
    staj_puan = staj.get("puan", 0)
    staj_bar = "█" * (staj_puan // 10) + "░" * (10 - staj_puan // 10)
    print(f"\n🎯 STAJ UYGUNLUGU: {staj_puan}/100  [{staj_bar}]")
    print(f"   {staj.get('yorum', '-')}")

    meta = result.get("_meta", {})
    print(f"\n{'─'*60}")
    print(f"   Model: {meta.get('model', MODEL)}  |  Token: {meta.get('input_tokens',0)} giris + {meta.get('output_tokens',0)} cikis")
    print("=" * 60 + "\n")


def save_report(result: dict, output_path: str = "cv_raporu.json"):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"💾 Rapor kaydedildi: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("\n📌 Kullanim:")
        print("   python3 analyzer.py <cv.pdf> [hedef_pozisyon]")
        print("\n📌 Ornekler:")
        print("   python3 analyzer.py cv.pdf")
        print('   python3 analyzer.py cv.pdf "Backend Developer"')
        print("\n📌 Mevcut pozisyon onerileri:")
        for r in TARGET_ROLES:
            print(f"   • {r}")
        sys.exit(1)

    pdf_path = sys.argv[1]
    target_role = sys.argv[2] if len(sys.argv) > 2 else None

    if not os.environ.get("GROQ_API_KEY"):
        print("\n❌ HATA: GROQ_API_KEY bulunamadi!")
        print("   .env dosyasina su satiri ekle:")
        print("   GROQ_API_KEY=gsk_...")
        print("   Ucretsiz key: https://console.groq.com")
        sys.exit(1)

    try:
        result = analyze_cv(pdf_path, target_role)
        print_report(result, target_role)
        save_report(result)
    except FileNotFoundError as e:
        print(f"\n❌ Dosya hatasi: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
        raise


if __name__ == "__main__":
    main()
