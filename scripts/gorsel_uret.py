#!/usr/bin/env python3
"""Afiş sahnelerini bir istem listesinden (istemler.json) üretir; sağlayıcıdan bağımsızdır.

Sağlayıcılar: codex (Codex CLI'nin yerleşik görsel aracı), gemini (Gemini API, GEMINI_API_KEY),
bailian (Alibaba `bl` CLI), elle (istemleri dosyaya yazar; görseli herhangi bir uygulamada üretip klasöre koyarsın).

Varsayılan `--saglayici bul` hiçbir şey üretmez, ücret doğurmaz: bu makinede neyin hazır olduğunu ve neyin eksik
olduğunu söyler. Üretim kota/ücret harcadığı için sağlayıcı açıkça seçilir. Var olan görsel yeniden üretilmez.

Kullanım:
  python3 scripts/gorsel_uret.py istemler.json --cikti hikaye-gorsel
  python3 scripts/gorsel_uret.py istemler.json --cikti hikaye-gorsel --saglayici codex [--yalniz s03,s05 --yeniden]

Sınaç'ta ağa çıkan tek betik budur; denetçi ve ön-kontrol ağsız kalır. İstemlere kişisel veri yazma.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SAGLAYICILAR = ("codex", "gemini", "bailian", "elle")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_MODEL = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-nano-banana-2.1")
PARALEL = {"codex": 2, "gemini": 3, "bailian": 4, "elle": 1}


def liste_oku(yol: Path) -> dict:
    d = json.loads(yol.read_text(encoding="utf-8"))
    if not isinstance(d.get("sahneler"), list) or not d["sahneler"]:
        raise ValueError("istem listesinde 'sahneler' boş")
    for s in d["sahneler"]:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", s.get("ad", "")) or not s.get("sahne", "").strip():
            raise ValueError(f"geçersiz sahne: {s.get('ad')!r} (ad: harf/rakam/-/_; sahne boş olamaz)")
    adlar = [s["ad"] for s in d["sahneler"]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sahne adları yinelenmiş")
    return d


def istem_kur(liste: dict, sahne: dict, referansli: bool = False) -> str:
    """Ortak stil + (karakterli sahnede) kahraman tarifi + sahne + yazı yasağı."""
    parcalar = [sahne.get("stil") or liste.get("stil", "")]
    if not sahne.get("karaktersiz") and liste.get("karakter"):
        parcalar.append("The hero is " + liste["karakter"])
        if referansli:
            parcalar.append("Keep the hero identical to the attached reference image (face, colors, clothes)")
    parcalar.append("Scene: " + sahne["sahne"])
    parcalar.append(liste.get("yasak") or "no text, no letters, no numbers, no watermark")
    if sahne.get("karaktersiz"):
        parcalar.append("no characters")
    return ". ".join(p.strip().rstrip(".") for p in parcalar if p.strip()) + "."


def hazir_saglayicilar(env=None, bul=shutil.which) -> dict:
    env = os.environ if env is None else env
    return {
        "codex": bool(bul("codex")),
        "gemini": bool(env.get("GEMINI_API_KEY")),
        "bailian": bool(bul("bl")),
        "elle": True,
    }


def komut_kur(saglayici: str, istem: str, ad: str, oran: str, gecici: Path, referans: Path | None):
    """(komut, stdin, ek ortam) döndürür; yalnız komut satırı sağlayıcıları için."""
    if saglayici == "codex":
        metin = (f"$imagegen Generate one {oran} landscape image. {istem} "
                 f"Save the resulting PNG in the current directory as {ad}.png. Do nothing else.")
        komut = ["codex", "exec", "-s", "workspace-write", "--skip-git-repo-check",
                 "-c", "model_reasoning_effort=low"]
        if referans:
            komut += ["-i", str(referans.resolve())]
        return komut + ["-"], metin, {}
    if saglayici == "bailian":
        komut = ["bl", "image", "generate", "--prompt", istem, "--size", oran, "--watermark", "false",
                 "--out-dir", str(gecici), "--out-prefix", ad, "--quiet"]
        return komut, None, {"BAILIAN_CALLER_TYPE": "script", "BAILIAN_CALLER_NAME": "sinac"}
    raise ValueError(saglayici)


def gemini_govdesi(istem: str, oran: str, referans: Path | None) -> dict:
    girdi = [{"type": "text", "text": istem}]
    if referans:
        tur = "image/png" if referans.suffix.lower() == ".png" else "image/jpeg"
        girdi.append({"type": "image", "mime_type": tur,
                      "data": base64.b64encode(referans.read_bytes()).decode("ascii")})
    return {"model": GEMINI_MODEL, "input": girdi,
            "response_format": {"type": "image", "aspect_ratio": oran}}


def gemini_gorseli(yanit: dict) -> bytes:
    for adim in yanit.get("steps", []):
        if adim.get("type") != "model_output":
            continue
        for parca in adim.get("content", []):
            if parca.get("type") == "image" and parca.get("data"):
                return base64.b64decode(parca["data"])
    raise RuntimeError("Gemini yanıtında görsel yok")


def _gorsel_mi(yol: Path) -> bool:
    with yol.open("rb") as f:
        bas = f.read(12)
    return bas.startswith(b"\x89PNG") or bas.startswith(b"\xff\xd8\xff") or bas[8:12] == b"WEBP"


def ham_uret(saglayici: str, istem: str, ad: str, oran: str, gecici: Path, referans: Path | None,
             calistir=subprocess.run) -> Path:
    if saglayici == "gemini":
        istek = urllib.request.Request(
            GEMINI_URL, data=json.dumps(gemini_govdesi(istem, oran, referans)).encode("utf-8"),
            headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(istek, timeout=300) as r:
                veri = json.load(r)
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"Gemini HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}") from None
        hedef = gecici / f"{ad}.png"
        hedef.write_bytes(gemini_gorseli(veri))
    else:
        komut, girdi, ortam = komut_kur(saglayici, istem, ad, oran, gecici, referans)
        ek = {"input": girdi} if girdi is not None else {"stdin": subprocess.DEVNULL}
        sonuc = calistir(komut, capture_output=True, text=True, cwd=str(gecici),
                         env={**os.environ, **ortam}, timeout=600, **ek)
        if sonuc.returncode != 0:
            raise RuntimeError(f"{saglayici} çıkış {sonuc.returncode}: {(sonuc.stderr or sonuc.stdout)[-300:]}")
        adaylar = sorted(p for p in gecici.glob(f"{ad}*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"))
        if not adaylar:
            raise RuntimeError(f"{saglayici} görsel dosyası bırakmadı")
        hedef = adaylar[0]
    if not _gorsel_mi(hedef):
        raise RuntimeError("üretilen dosya görsel değil")
    return hedef


def jpg_yap(kaynak: Path, hedef: Path, genislik: int) -> None:
    """Uzun kenarı küçültüp JPEG'e çevirir (Pillow, yoksa macOS sips)."""
    try:
        from PIL import Image
    except ImportError:
        if not shutil.which("sips"):
            raise RuntimeError("JPEG dönüştürmek için Pillow kur: pip install pillow") from None
        subprocess.run(["sips", "-Z", str(genislik), "-s", "format", "jpeg", "-s", "formatOptions", "82",
                        str(kaynak), "--out", str(hedef)], check=True, capture_output=True)
        return
    with Image.open(kaynak) as g:
        g = g.convert("RGB")
        g.thumbnail((genislik, genislik))
        g.save(hedef, "JPEG", quality=82)


def tablo_yap(klasor: Path, adlar: list) -> Path | None:
    """Gözle denetim için tek sayfalık küçük resim tablosu (Pillow varsa)."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    var = [a for a in adlar if (klasor / f"{a}.jpg").is_file()]
    if not var:
        return None
    sayfa = Image.new("RGB", (1600, 300 * ((len(var) + 3) // 4)), "white")
    ciz = ImageDraw.Draw(sayfa)
    for i, ad in enumerate(var):
        x, y = (i % 4) * 400, (i // 4) * 300
        with Image.open(klasor / f"{ad}.jpg") as g:
            g.thumbnail((400, 300))
            sayfa.paste(g, (x, y))
        ciz.rectangle([x, y, x + 60, y + 16], fill="white")
        ciz.text((x + 4, y + 2), ad, fill="black")
    yol = klasor / "_tablo.png"
    sayfa.save(yol)
    return yol


def elle_dosyasi(liste: dict, sahneler: list, cikti: Path) -> Path:
    satirlar = ["# Görsel istemleri (elle üretim)", "",
                "Her istemi bir görsel aracında üret (ChatGPT, Gemini uygulaması ya da başka bir araç), dosyayı bu",
                "klasöre verilen adla `.png` olarak kaydet, sonra betiği `--saglayici elle` ile yeniden çalıştır.",
                "Kahramanlı sahnelerde ilk onayladığın görseli referans olarak ekle.", ""]
    for s in sahneler:
        oran = s.get("oran") or liste.get("oran", "4:3")
        satirlar += [f"## {s['ad']}.png ({oran})", "", "```text", istem_kur(liste, s), "```", ""]
    yol = cikti / "ISTEMLER.md"
    yol.write_text("\n".join(satirlar), encoding="utf-8")
    return yol


def uret(liste: dict, cikti: Path, saglayici: str, yalniz=None, yeniden=False, referans: Path | None = None,
         paralel: int | None = None, calistir=subprocess.run) -> dict:
    sahneler = liste["sahneler"]
    if yalniz:
        bilinmeyen = set(yalniz) - {s["ad"] for s in sahneler}
        if bilinmeyen:
            raise ValueError(f"listede olmayan sahne: {', '.join(sorted(bilinmeyen))}")
        sahneler = [s for s in sahneler if s["ad"] in yalniz]
    cikti.mkdir(parents=True, exist_ok=True)
    isler = [s for s in sahneler if yeniden or not (cikti / f"{s['ad']}.jpg").is_file()]
    sonuc = {"uretilen": [], "atlanan": [s["ad"] for s in sahneler if s not in isler], "hata": {}, "bekleyen": []}

    def genislik(s):
        return int(s.get("genislik") or liste.get("genislik", 900))

    if saglayici == "elle":
        for s in isler:
            ham = next((cikti / f"{s['ad']}{u}" for u in (".png", ".jpeg", ".webp")
                        if (cikti / f"{s['ad']}{u}").is_file()), None)
            if ham and _gorsel_mi(ham):
                jpg_yap(ham, cikti / f"{s['ad']}.jpg", genislik(s))
                sonuc["uretilen"].append(s["ad"])
            else:
                sonuc["bekleyen"].append(s["ad"])
        if sonuc["bekleyen"]:
            elle_dosyasi(liste, [s for s in isler if s["ad"] in sonuc["bekleyen"]], cikti)
        return sonuc

    def tek(sahne):
        ad = sahne["ad"]
        ref = None if sahne.get("karaktersiz") else referans
        try:
            with tempfile.TemporaryDirectory(prefix="sinac-gorsel-") as g:
                ham = ham_uret(saglayici, istem_kur(liste, sahne, bool(ref)), ad,
                               sahne.get("oran") or liste.get("oran", "4:3"), Path(g), ref, calistir)
                jpg_yap(ham, cikti / f"{ad}.jpg", genislik(sahne))
            return ad, None
        except Exception as e:  # bir sahnenin hatası ötekileri durdurmaz
            return ad, str(e)

    with ThreadPoolExecutor(max_workers=max(1, paralel or PARALEL[saglayici])) as havuz:
        for ad, hata in havuz.map(tek, isler):
            if hata:
                sonuc["hata"][ad] = hata
            else:
                sonuc["uretilen"].append(ad)
    return sonuc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("liste", type=Path, help="istemler.json")
    ap.add_argument("--cikti", "-o", type=Path, required=True, help="Görsel klasörü")
    ap.add_argument("--saglayici", choices=("bul",) + SAGLAYICILAR, default="bul")
    ap.add_argument("--yalniz", help="Virgülle sahne adları")
    ap.add_argument("--yeniden", action="store_true", help="Var olan görseli de yeniden üret")
    ap.add_argument("--referans", type=Path, help="Kahraman tutarlılığı için referans görsel (codex, gemini)")
    ap.add_argument("--paralel", type=int)
    a = ap.parse_args(argv)
    try:
        liste = liste_oku(a.liste)
    except (OSError, ValueError) as e:
        print(f"istem listesi okunamadı: {e}", file=sys.stderr)
        return 2
    yalniz = [x.strip() for x in a.yalniz.split(",") if x.strip()] if a.yalniz else None
    hazir = hazir_saglayicilar()

    if a.saglayici == "bul":
        eksik = [s["ad"] for s in liste["sahneler"] if not (a.cikti / f"{s['ad']}.jpg").is_file()]
        print("Hazır sağlayıcılar: " + ", ".join(k for k, v in hazir.items() if v))
        print(f"Eksik görsel: {len(eksik)}/{len(liste['sahneler'])} {' '.join(eksik)}".rstrip())
        print("Hiçbir şey üretilmedi. Üretim kota/ücret harcar: --saglayici codex|gemini|bailian|elle seç.")
        return 0
    if not hazir[a.saglayici]:
        print(f"{a.saglayici} bu makinede hazır değil (codex/bl komutu ya da GEMINI_API_KEY eksik).", file=sys.stderr)
        return 2
    if a.referans and a.saglayici in ("bailian", "elle"):
        print("not: bu yol referans görseli kullanmaz; kahraman tarifi istemde kalır.", file=sys.stderr)
        a.referans = None
    if a.referans and not a.referans.is_file():
        print(f"referans yok: {a.referans}", file=sys.stderr)
        return 2
    try:
        s = uret(liste, a.cikti, a.saglayici, yalniz, a.yeniden, a.referans, a.paralel)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 2
    print(f"Üretilen: {len(s['uretilen'])} · atlanan (var): {len(s['atlanan'])} · hata: {len(s['hata'])} "
          f"· elle bekleyen: {len(s['bekleyen'])}")
    for ad, h in s["hata"].items():
        print(f"  ✗ {ad}: {h}", file=sys.stderr)
    if s["bekleyen"]:
        print(f"İstemler: {a.cikti / 'ISTEMLER.md'}")
    tablo = tablo_yap(a.cikti, [x["ad"] for x in liste["sahneler"]])
    if tablo:
        print(f"Gözle denetle: {tablo}")
    return 1 if s["hata"] else (3 if s["bekleyen"] else 0)


if __name__ == "__main__":
    raise SystemExit(main())
