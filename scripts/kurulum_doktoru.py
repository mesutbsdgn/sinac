#!/usr/bin/env python3
"""Sınaç kurulumunu denetler. Dosya indirmez, paket kurmaz, örneği değiştirmez."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys

KOK = Path(__file__).resolve().parents[1]


def ornek_dene(kok):
    komut = [sys.executable, "-B", "-X", "utf8", str(kok / "scripts/ogretim_denetim.py"),
             str(kok / "ornekler/ilk-not.md"), "--json"]
    try:
        p = subprocess.run(komut, capture_output=True, encoding="utf-8", timeout=45)
        rapor = json.loads(p.stdout)
        return (p.returncode == 1 and rapor["karar"] == "yayına engel var"
                and any(b["kural"] == "yer_tutucu" and b["satir"] == 19
                        and b["duzey"] == "HATA" for b in rapor["bulgular"]))
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        return False


def incele(kok=KOK):
    sonuclar = []

    def ekle(ad, var, oneri="", zorunlu=False):
        sonuclar.append(dict(ad=ad, var=bool(var), zorunlu=zorunlu, oneri="" if var else oneri))

    ekle("Python 3.9+", sys.version_info >= (3, 9), "Python 3.9 veya üstünü kullanın.", True)
    for ad in ("SKILL.md", "scripts/ogretim_denetim.py", "references/ogretim-alanlari.json",
               "references/ogretim.md", "ornekler/ilk-not.md"):
        ekle(ad, (kok / ad).is_file(), "Eksik dosyayı aynı sürümden geri yükleyin.", True)
    ekle("Örnek not denetimi", all(s["var"] for s in sonuclar) and ornek_dene(kok),
         "Örnek notu ve motoru kontrol edin. docs/kurulum.md dosyasına bakın.", True)
    for arac in ("pdftotext", "pdfimages", "pdftoppm"):
        ekle(arac, shutil.which(arac), "PDF için Poppler kurun ve PATH ayarını kontrol edin.")
    for paket in ("markdown", "playwright", "weasyprint"):
        ekle(paket, importlib.util.find_spec(paket),
             "Afiş için Markdown ve Playwright kurun." if paket != "weasyprint"
             else "Yalnız PDF için isteğe bağlı yedek motor.")
    if importlib.util.find_spec("playwright"):
        # İzole süreç, arızalı veya eksik tarayıcıda doktor çalışmaya devam eder.
        kod = """from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    for kanal in ('chrome', None):
        try:
            t = p.chromium.launch(channel=kanal) if kanal else p.chromium.launch()
            t.close()
            break
        except Exception:
            pass
    else:
        raise SystemExit(1)
"""
        try:
            var = subprocess.run([sys.executable, "-B", "-c", kod], capture_output=True,
                                 timeout=30).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            var = False
        ekle("Chrome veya Chromium açılışı", var, "python -m playwright install chromium")
    try:
        from fransizca_kaynak import kok_bul
        kitaplik = kok_bul(None)
    except (ImportError, OSError, AttributeError, TypeError):
        kitaplik = None
    ekle("Fransızca kaynak dizini", kitaplik, "Kitaplıksız çalışabilirsiniz. Kaynak eşleştirmesi yapılmaz.")
    return {"temel_hazir": all(s["var"] for s in sonuclar if s["zorunlu"]), "kontroller": sonuclar}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    sonuc = incele()
    if args.json:
        print(json.dumps(sonuc, ensure_ascii=False, indent=2))
    else:
        print("Sınaç · Kurulum doktoru")
        for s in sonuc["kontroller"]:
            durum = "TAMAM" if s["var"] else "EKSİK" if s["zorunlu"] else "İSTEĞE BAĞLI"
            print(f"[{durum}] {s['ad']}  {s['oneri']}".rstrip())
        print("Temel denetim hazır." if sonuc["temel_hazir"] else "Temel denetim hazır değil.")
    return 0 if sonuc["temel_hazir"] else 1


if __name__ == "__main__":
    sys.exit(main())
