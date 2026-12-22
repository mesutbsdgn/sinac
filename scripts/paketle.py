#!/usr/bin/env python3
"""Sohbet rehberi ve taşınabilir beceri paketini yerel Git kaydından üretir."""
import argparse
import json
import re
import subprocess
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
DOSYALAR = (
    "SKILL.md", "LICENSE", "SINAC-CHATGPT.md", "docs/kurulum.md", "docs/uyumluluk.md",
    "docs/kanitlar.md", "ornekler/ilk-not.md", "ornekler/ilk-rapor.md",
    "scripts/ogretim_denetim.py", "scripts/kurulum_doktoru.py", "scripts/afis_kapsam.py",
    "scripts/fransizca_hazirlik.py", "scripts/fransizca_kaynak.py",
    "scripts/fransizca_afis_uret.py", "scripts/gorsel_uret.py", "scripts/sinac_mcp.py",
    "references/ogretim-alanlari.json", "references/ogretim.md", "references/afis-kapsam.md",
    "references/fransizca-afis.md", "references/fransizca-hazirlik.md",
    "references/gorsel-ve-oyunlastirma.md",
)


def paketle(hedef):
    hedef.mkdir(parents=True, exist_ok=True)
    # Sadece izlenen varlıklar. Çalışma klasöründeki kişisel ayarlar ve belgeler dışarıda kalır.
    izlenen = subprocess.check_output(["git", "ls-files", "-z", "--", "assets"], cwd=KOK)
    varliklar = [s for s in izlenen.decode("utf-8").split("\0") if s]
    if not varliklar:
        raise ValueError("Şablon ve görsel bulunamadı. Git çalışma kopyasını kullanın.")
    rehber = (KOK / "SINAC-CHATGPT.md").read_text(encoding="utf-8")
    for uzanti in ("txt", "md"):
        # Kodlama bilgisi iletilmediğinde TXT okuyucularının UTF-8 algılamasına yardımcı ol.
        kodlama = "utf-8-sig" if uzanti == "txt" else "utf-8"
        (hedef / ("SINAC-CHATGPT." + uzanti)).write_bytes(rehber.encode(kodlama))
    surum = re.search(r'(?m)^  version: "([0-9.]+)"$', (KOK / "SKILL.md").read_text(encoding="utf-8"))
    if not surum or surum[1] not in rehber.splitlines()[0]:
        raise ValueError("SKILL.md ve sohbet rehberi sürümlerini kontrol edin.")
    manifest = {"name": "sinac", "description": "Sınaç ders notu denetleyicisi",
                "version": surum[1], "author": {"name": "mesutbsdgn"}}

    def ekle(arsiv, isim, icerik):
        bilgi = zipfile.ZipInfo(isim)
        bilgi.create_system = 3
        bilgi.external_attr = 0o100644 << 16
        arsiv.writestr(bilgi, icerik, compress_type=zipfile.ZIP_DEFLATED)

    with zipfile.ZipFile(hedef / "SINAC-CHATGPT.zip", "w") as paket, \
            zipfile.ZipFile(hedef / "SINAC-CLAUDE-CODE.zip", "w") as eklenti:
        ekle(eklenti, ".claude-plugin/plugin.json", json.dumps(manifest).encode())
        ekle(eklenti, "README.md", (KOK / "docs/claude-plugin.md").read_bytes())
        ekle(eklenti, ".claude-plugin/icon.svg", (KOK / "assets/sinac-logo.svg").read_bytes())
        ekle(eklenti, "LICENSE", (KOK / "LICENSE").read_bytes())
        for ad in sorted((*DOSYALAR, *varliklar)):
            yol = KOK / ad
            if yol.is_symlink() or KOK not in yol.resolve().parents:
                raise ValueError("Paket dışına bağlantı: " + ad)
            veri = yol.read_bytes()
            ekle(paket, "sinac/" + ad, veri)
            ekle(eklenti, "skills/sinac/" + ad, veri)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cikti", type=Path, required=True)
    paketle(ap.parse_args().cikti)
