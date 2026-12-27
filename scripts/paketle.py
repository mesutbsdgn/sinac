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
    "SKILL.md", "LICENSE", "BASLAT.txt", "SINAC-CHATGPT.md", "docs/kurulum.md", "docs/uyumluluk.md",
    "docs/kanitlar.md", "ornekler/ilk-not.md", "ornekler/ilk-rapor.md",
    "scripts/video_denetim.py", "scripts/gorsel_ihtiyac.py", "references/video.md",
    "scripts/ogretim_denetim.py", "scripts/kurulum_doktoru.py", "scripts/afis_kapsam.py",
    "scripts/fransizca_hazirlik.py", "scripts/fransizca_kaynak.py",
    "scripts/fransizca_afis_uret.py", "scripts/gorsel_uret.py", "scripts/sinac_mcp.py",
    "references/ogretim-alanlari.json", "references/ogretim.md", "references/afis-kapsam.md",
    "references/fransizca-afis.md", "references/fransizca-hazirlik.md",
    "references/gorsel-ve-oyunlastirma.md",
)


KOMUTLAR = {"baslat", "denetle", "duzelt", "yenidenuret", "kiyasla", "sina", "rapor", "yardim"}


def rehberi_dogrula(rehber, surum):
    satirlar = rehber.strip().splitlines()
    if (not satirlar or not satirlar[0].startswith(f"# Sınaç {surum} ")
            or satirlar[-1] != f"Rehber sonu • Sınaç {surum}"):
        raise ValueError("Sohbet rehberi eksik veya sürüm bilgisi farklı.")
    komutlar = re.findall(r"^- `/([a-z]+)` — .+$", rehber, re.M)
    if len(komutlar) != len(KOMUTLAR) or set(komutlar) != KOMUTLAR:
        raise ValueError("Eksik veya yinelenen sohbet komutu.")
    if re.findall(r"^(\d+)\. \*\*", rehber, re.M) != list("12345678"):
        raise ValueError("Sekiz değerlendirme boyutu eksik veya sırası yanlış.")


def paketle(hedef):
    hedef.mkdir(parents=True, exist_ok=True)
    # Sadece izlenen varlıklar. Çalışma klasöründeki kişisel ayarlar ve belgeler dışarıda kalır.
    izlenen = subprocess.check_output(["git", "ls-files", "-z", "--", "assets"], cwd=KOK)
    varliklar = [s for s in izlenen.decode("utf-8").split("\0") if s]
    if not varliklar:
        raise ValueError("Şablon ve görsel bulunamadı. Git çalışma kopyasını kullanın.")
    rehber = (KOK / "SINAC-CHATGPT.md").read_text(encoding="utf-8")
    surum = re.search(r'(?m)^  version: "([0-9.]+)"$', (KOK / "SKILL.md").read_text(encoding="utf-8"))
    if not surum:
        raise ValueError("SKILL.md sürümü bulunamadı.")
    rehberi_dogrula(rehber, surum[1])
    mesaj = (KOK / "BASLAT.txt").read_text(encoding="utf-8-sig")
    # TXT okuyucuları için UTF-8 işareti, Markdown için yalın UTF-8.
    (hedef / "BASLAT.txt").write_bytes(mesaj.encode("utf-8-sig"))
    (hedef / "SINAC-CHATGPT.txt").write_bytes(rehber.encode("utf-8-sig"))
    (hedef / "SINAC-CHATGPT.md").write_bytes(rehber.encode("utf-8"))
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
