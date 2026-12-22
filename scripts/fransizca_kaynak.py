#!/usr/bin/env python3
"""Yerel Fransızca kitaplığında kalıp ve konu arar; belgedeki cümlelerin kaynağını dökümler. Ağsız; kitaplara yazmaz.

Kitap metinleri depoya kopyalanmaz: betik, kullanıcının diskindeki `.md` kitaplığını her çalışmada yerinde okur.

Kullanım:
  python3 scripts/fransizca_kaynak.py --kitapliksiz --belge AFIS.md --rapor AFIS.kaynak.md
  python3 scripts/fransizca_kaynak.py --liste
  python3 scripts/fransizca_kaynak.py --konu "olumsuzluk ne pas aimer"
  python3 scripts/fransizca_kaynak.py --kalip "Comment tu t'appelles"
  python3 scripts/fransizca_kaynak.py --belge AFIS.md [--rapor AFIS.kaynak.md]
  python3 scripts/fransizca_kaynak.py --duzeltme-ekle "yanlış biçim" "doğru biçim"

Rapor dışında yalnızca düzeltme defterine yazar (<kök>/_SISTEM/hoca-duzeltmeleri.tsv), o da yalnız --duzeltme-ekle ile.

Kitaplık kökü sırasıyla: --proje-kok, SINAC_FRANSIZCA_KOK, beceri kökündeki yerel-kaynak.json ({"kok": …, "hoca": …}).
Çıkış: 0 tamam · 2 kullanım/kaynak hatası · 3 kaynak taranmadı veya eşleşmeyen ifade var.

"Bulundu" cümlenin bir kitapta geçtiğini gösterir, o bağlamda doğru olduğunu kanıtlamaz. "Bulunamadı" yanlış demek
değildir (kitaplıkta yok ya da OCR bozmuş olabilir); hocaya ya da birincil kaynağa sorulur.
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

BECERI = Path(__file__).resolve().parent.parent
YEREL_AYAR = BECERI / "yerel-kaynak.json"
HOCA_VARSAYILAN = "_SISTEM/hoca-kaliplari.md"
DUZELTME_VARSAYILAN = "_SISTEM/hoca-duzeltmeleri.tsv"
# (klasör, katman): küçük katman önce gösterilir
KLASORLER = (
    ("KITAPLIK/03_GRAMER", "kural"),
    ("KITAPLIK/04_FIIL-CEKIM", "kural"),
    ("KITAPLIK/01_DERS-KITAPLARI", "ders"),
    ("KITAPLIK/02_ALISTIRMA", "ornek"),
    ("KITAPLIK/05_KONUSMA-KELIME", "ornek"),
)
# İngilizce anlatımlı ve kişisel çalışma kaynakları: kural kaynağı değil, yalnız örnek
ORNEK_SAYILAN = ("Easy-French", "Ek-Gramer-Notlari", "Collins-Easy-Learning", "Conjugation-Course")
DISLANAN = ("00-INDEKS", "Turkce-Ozet")  # dizin ve yapay zekâ özeti kaynak sayılmaz
SIRA = {"hoca": 0, "kural": 1, "ders": 2, "ornek": 3}
SAYFA = re.compile(r"<!--\s*sayfa\s+(\d+)[^>]*-->")


def duz(metin: str) -> str:
    """Karşılaştırma biçimi: aksanlar korunur, büyük-küçük, tırnak ve noktalama farkı silinir."""
    m = unicodedata.normalize("NFC", metin).replace("’", "'").replace("‘", "'").casefold()
    return " ".join(re.sub(r"[^\w']+|_", " ", m).split())


def aksansiz(metin: str) -> str:
    m = unicodedata.normalize("NFD", metin.casefold().replace("ı", "i"))
    return "".join(c for c in m if not unicodedata.combining(c))


def ayar_oku(yol: Path = YEREL_AYAR) -> dict:
    try:
        return json.loads(yol.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def kok_bul(secim: str | None, env=None, ayar: dict | None = None) -> Path | None:
    env = os.environ if env is None else env
    ayar = ayar_oku() if ayar is None else ayar
    for aday in (secim, env.get("SINAC_FRANSIZCA_KOK"), ayar.get("kok")):
        if aday:
            p = Path(aday).expanduser()
            return p if p.is_dir() else None
    return None


def _sayfalar(dosya: Path):
    """(sayfa no ya da None, başlangıç satırı, sayfa metni)"""
    sayfa, bas, tampon = None, 1, []
    for no, satir in enumerate(dosya.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        m = SAYFA.search(satir)
        if m:
            if tampon:
                yield sayfa, bas, "\n".join(tampon)
            sayfa, bas, tampon = int(m.group(1)), no, []
            continue
        tampon.append(satir)
    if tampon:
        yield sayfa, bas, "\n".join(tampon)


def kitaplik_oku(kok: Path, hoca: Path | None = None, duzeltmeler: list = ()) -> list:
    parcalar = []

    def ekle(dosya: Path, kitap: str, katman: str):
        goreli = str(dosya.relative_to(kok)) if kok in dosya.parents else dosya.name
        for sayfa, satir, metin in _sayfalar(dosya):
            d = duz(metin)
            if d:
                parcalar.append({"kitap": kitap, "katman": katman, "dosya": goreli, "sayfa": sayfa,
                                 "satir": satir, "metin": metin, "duz": f" {d} "})

    if hoca and hoca.is_file():
        ekle(hoca, "Hocanın kalıpları", "hoca")
    for no, (_, dogru, _t) in enumerate(duzeltmeler, 1):
        parcalar.append({"kitap": "Hoca düzeltmesi", "katman": "hoca", "dosya": DUZELTME_VARSAYILAN, "sayfa": None,
                         "satir": no + 1, "metin": dogru, "duz": f" {duz(dogru)} "})
    for klasor, katman in KLASORLER:
        taban = kok / klasor
        if not taban.is_dir():
            continue
        for dosya in sorted(taban.rglob("*.md")):
            if any(d in dosya.name for d in DISLANAN):
                continue
            bolum = dosya.relative_to(taban).parts
            # kitap adı: ders kitaplarında seviye klasörünün altındaki ad
            ad = bolum[1] if katman == "ders" and len(bolum) > 1 else bolum[0]
            k = "ornek" if any(o in str(dosya) for o in ORNEK_SAYILAN) else katman
            ekle(dosya, ad[:-3] if ad.endswith(".md") else ad, k)
    return parcalar


def yer(p: dict) -> str:
    konum = f"s. {p['sayfa']}" if p["sayfa"] is not None else f"satır {p['satir']}"
    return f"[{p['katman']}] {p['kitap']} · {konum} · {p['dosya']}:{p['satir']}"


def kalip_ara(parcalar: list, kalip: str, limit: int = 3) -> dict:
    """'…' yerine en çok 4 sözcük girebilir; parçalar sırayla aranır. Sonuç katman sırasıyla, kitap başına bir kez."""
    bolumler = [re.escape(duz(b)) for b in re.split(r"…|\.\.\.", kalip) if duz(b)]
    if not bolumler:
        return {"sayi": 0, "kitap_sayisi": 0, "yerler": []}
    desen = re.compile(" " + r"(?: [\w']+){0,4} ".join(bolumler) + " ")
    vuran = [p for p in parcalar if desen.search(p["duz"])]
    vuran.sort(key=lambda p: (SIRA[p["katman"]], p["kitap"], p["satir"]))
    ilk = {}
    for p in vuran:
        ilk.setdefault(p["kitap"], p)
    return {"sayi": len(vuran), "kitap_sayisi": len(ilk), "yerler": [yer(p) for p in list(ilk.values())[:limit]]}


def konu_ara(parcalar: list, sorgu: str, limit: int = 8) -> list:
    terimler = [t for t in aksansiz(duz(sorgu)).split() if len(t) > 1]
    if not terimler:
        return []
    desenler = [re.compile(rf"\b{re.escape(t)}") for t in terimler]
    sonuc = []
    for p in parcalar:
        n = aksansiz(p["duz"])
        sayilar = [len(d.findall(n)) for d in desenler]
        kapsam = sum(1 for s in sayilar if s)
        if not kapsam:
            continue
        basliklar = aksansiz(" ".join(s for s in p["metin"].splitlines() if s.lstrip().startswith("#")))
        puan = (kapsam, sum(1 for d in desenler if d.search(basliklar)), min(sum(sayilar), 20))
        satirlar = [s.strip() for s in p["metin"].splitlines() if s.strip()]
        ornek = next((s for s in satirlar if any(d.search(aksansiz(s)) for d in desenler)), "")
        sonuc.append((puan, SIRA[p["katman"]], p["dosya"], p["satir"], yer(p), ornek[:160]))
    sonuc.sort(key=lambda x: (-x[0][0], x[1], -x[0][1], -x[0][2], x[2], x[3]))
    return [{"yer": x[4], "ornek": x[5]} for x in sonuc[:limit]]


def duzeltme_oku(yol: Path) -> list:
    """[(yanlış, doğru, tarih)]; dosya yoksa boş."""
    if not yol.is_file():
        return []
    satirlar = (s.split("\t") for s in yol.read_text(encoding="utf-8").splitlines() if not s.startswith("#"))
    return [(s[0], s[1], s[2] if len(s) > 2 else "") for s in satirlar if len(s) > 1 and s[0] and s[1]]


def duzeltme_ekle(yol: Path, yanlis: str, dogru: str, tarih: str | None = None) -> None:
    """Aynı yanlışın eski kaydı ve yeni kararla ters düşen kayıt silinir: son söz geçerlidir."""
    yanlis, dogru = (" ".join(x.split()) for x in (yanlis, dogru))
    if not yanlis or not dogru or yanlis == dogru:
        raise ValueError("yanlış ve doğru biçim dolu ve birbirinden farklı olmalı")
    kalan = [k for k in duzeltme_oku(yol) if k[0] != yanlis and k[0] != dogru]
    kalan.append((yanlis, dogru, tarih or datetime.date.today().isoformat()))
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text("# yanlış\tdoğru\ttarih\n" + "".join("\t".join(k) + "\n" for k in kalan), encoding="utf-8")


def yinelenen_hatalar(metin: str, duzeltmeler: list) -> list:
    """Daha önce düzeltilmiş biçimlerden belgede yine geçenler."""
    gorunen = html.unescape(re.sub(r"<!--.*?-->|<style\b.*?</style>|<[^>]+>", " ", metin, flags=re.S | re.I))
    gorunen = " ".join(gorunen.split())
    bulunan = []
    for yanlis, dogru, _ in duzeltmeler:
        if duz(yanlis) == duz(dogru):  # yalnız noktalama, büyük harf ya da boşluk düzeltmesi
            var = yanlis in gorunen.replace(dogru, " ")
        else:
            kalan = re.sub(rf"(?<!\S){re.escape(duz(dogru))}(?!\S)", "|", duz(gorunen))  # bitişik yinelemeler dahil
            var = bool(duz(yanlis)) and f" {duz(yanlis)} " in f" {kalan} "
        if var:
            bulunan.append((yanlis, dogru))
    return bulunan


def belge_cumleleri(metin: str) -> list:
    """Belgedeki Fransızca cümleler. Ön bilgi, stil, yorum, silinebilir Türkçe katman ve okunuş atılır."""
    metin = re.sub(r"\A---\n.*?\n---\n", "", metin, flags=re.S)
    metin = re.sub(r"<!--.*?-->|<style\b.*?</style>|<svg\b.*?</svg>", " ", metin, flags=re.S | re.I)
    metin = re.sub(r"<(span|div)\b[^>]*class=[\"'][^\"']*\b(?:tr|cvp)\b[^\"']*[\"'][^>]*>.*?</\1>", "\n", metin,
                   flags=re.S | re.I)
    metin = re.sub(r"<span\b[^>]*class=[\"']bos[\"'][^>]*>\s*</span>", "…", metin, flags=re.I)
    metin = re.sub(r"<br\s*/?>", " ", metin, flags=re.I)
    metin = html.unescape(re.sub(r"<[^>]+>", "\n", metin))
    metin = re.sub(r"/[^/\n]{1,60}/", " ", metin)
    cikti, gorulen = [], set()
    for satir in metin.splitlines():
        for parca in re.split(r"(?<=[.!?])\s+|\s*·\s*|\s*\|\s*", satir):
            c = parca.strip(" \t-*#>①②③④⑤⑥")
            d = duz(c)
            if len(d.split()) < 2 or d in gorulen or re.search(r"[ğşıİ]", c) or not re.search(r"[a-zàâçéèêëîïôûùü]", d):
                continue
            gorulen.add(d)
            cikti.append(c)
    return cikti


def dokum(parcalar: list, cumleler: list) -> list:
    return [{"cumle": c, **kalip_ara(parcalar, c.rstrip(" .!?"))} for c in cumleler]


def rapor_yaz(ad: str, satirlar: list, yol: Path) -> None:
    var = [s for s in satirlar if s["sayi"]]
    yok = [s for s in satirlar if not s["sayi"]]
    c = [f"# Kaynak dökümü — {ad}", "",
         f"{len(satirlar)} cümle · kitaplıkta aynen geçen {len(var)} · bulunamayan {len(yok)}", "",
         "\"Geçiyor\" doğruluk kanıtı değildir; \"bulunamadı\" yanlış demek değildir.", "",
         "## Kitaplıkta bulunamayanlar (hocaya ya da birincil kaynağa sorulacak)", ""]
    c += [f"- [ ] {s['cumle']}" for s in yok] or ["- yok"]
    c += ["", "## Kitaplıkta geçenler", "", "| Cümle | Kitap sayısı | İlk yer |", "|---|---|---|"]
    c += [f"| {s['cumle'].replace('|', '/')} | {s['kitap_sayisi']} | {s['yerler'][0]} |" for s in var]
    yol.write_text("\n".join(c) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    is_ = ap.add_mutually_exclusive_group(required=True)
    is_.add_argument("--liste", action="store_true", help="Okunan kitapları listele")
    is_.add_argument("--konu", help="Konu sözcükleri (Türkçe ya da Fransızca)")
    is_.add_argument("--kalip", help="Fransızca kalıp ya da cümle")
    is_.add_argument("--belge", type=Path, help="Cümlelerinin kaynağı dökümlenecek belge")
    is_.add_argument("--duzeltme-ekle", nargs=2, metavar=("YANLIŞ", "DOĞRU"), help="Verilen düzeltmeyi deftere yaz")
    ap.add_argument("--kitapliksiz", action="store_true", help="Kaynak taramadan ifadeleri çıkar")
    ap.add_argument("--proje-kok")
    ap.add_argument("--duzeltmeler", type=Path, help="Düzeltme defteri (varsayılan: <kök>/_SISTEM/hoca-duzeltmeleri.tsv)")
    ap.add_argument("--hoca", type=Path, help="Hocanın kendi kalıp dosyası (.md); en önce bu okunur")
    ap.add_argument("--rapor", type=Path, help="--belge dökümünü bu dosyaya yaz")
    ap.add_argument("--limit", type=int, default=8)
    a = ap.parse_args(argv)

    if a.rapor and (not a.belge or a.belge.resolve() == a.rapor.resolve()):
        ap.error("--rapor için ayrı bir çıktı yolu ve --belge verin.")
    if a.kitapliksiz and (a.duzeltme_ekle or a.proje_kok or a.hoca or a.duzeltmeler):
        ap.error("--kitapliksiz ile kaynak veya düzeltme seçenekleri birlikte kullanılamaz.")
    ayar = {} if a.kitapliksiz else ayar_oku()
    if not isinstance(ayar, dict):
        ap.error("yerel-kaynak.json bir JSON nesnesi olmalı.")
    secim = a.proje_kok or os.environ.get("SINAC_FRANSIZCA_KOK") or ayar.get("kok")
    if secim and not isinstance(secim, str) and not a.kitapliksiz:
        ap.error("Kitaplık kökü bir dizin yolu olmalı.")
    kok = None if a.kitapliksiz else kok_bul(a.proje_kok, ayar=ayar)
    if kok is None:
        if not a.kitapliksiz and (secim or a.duzeltme_ekle or a.hoca or a.duzeltmeler or ayar.get("hoca")):
            ap.error("Kitaplık dizini bulunamadı. --proje-kok ile geçerli bir dizin verin.")
        mesaj = "Kitaplıksız çalışma · Kaynak karşılaştırması yapılmadı."
        print(mesaj)
        if a.belge:
            try:
                ifadeler = belge_cumleleri(a.belge.read_text(encoding="utf-8"))
                print(f"{len(ifadeler)} ifade · eşleşme sayısı ölçülmedi.")
                if a.rapor:
                    satirlar = ["# Kaynak incelemesi", "", mesaj, "", "## İncelenecek ifadeler", ""]
                    satirlar.extend("- [ ] " + x for x in ifadeler)
                    a.rapor.write_text("\n".join(satirlar) + "\n", encoding="utf-8")
            except (OSError, UnicodeError) as e:
                print(f"Belge okunamadı veya rapor yazılamadı. {e}", file=sys.stderr)
                return 2
        else:
            print("Konu ve kalıp aramak için --proje-kok ile kitaplık dizinini seçin.")
        return 3
    hoca = a.hoca or (Path(ayar["hoca"]).expanduser() if ayar.get("hoca") else kok / HOCA_VARSAYILAN)
    if a.hoca and not a.hoca.is_file():
        print(f"hoca dosyası yok: {a.hoca}", file=sys.stderr)
        return 2
    defter = a.duzeltmeler or kok / DUZELTME_VARSAYILAN
    if a.duzeltme_ekle:
        try:
            duzeltme_ekle(defter, *a.duzeltme_ekle)
        except (OSError, ValueError) as e:
            print(f"düzeltme yazılamadı: {e}", file=sys.stderr)
            return 2
        print(f"Kaydedildi: {a.duzeltme_ekle[0]} → {a.duzeltme_ekle[1]} ({defter})")
        return 0
    duzeltmeler = duzeltme_oku(defter)
    parcalar = kitaplik_oku(kok, hoca, duzeltmeler)
    if not parcalar:
        print("Kitaplıkta okunacak .md bulunamadı.", file=sys.stderr)
        return 2

    if a.liste:
        kitaplar = {}
        for p in parcalar:
            kitaplar.setdefault((SIRA[p["katman"]], p["katman"], p["kitap"]), 0)
            kitaplar[(SIRA[p["katman"]], p["katman"], p["kitap"])] += 1
        for (_, katman, ad), n in sorted(kitaplar.items()):
            print(f"[{katman}] {ad} · {n} sayfa/parça")
        print(f"Toplam: {len(kitaplar)} kaynak" + ("" if hoca.is_file() else " · hoca kalıp dosyası yok"))
        return 0
    if a.konu:
        s = konu_ara(parcalar, a.konu, a.limit)
        for x in s:
            print(f"{x['yer']}\n    {x['ornek']}")
        print(f"{len(s)} yer" if s else "Konu kitaplıkta bulunamadı.")
        return 0
    if a.kalip:
        s = kalip_ara(parcalar, a.kalip, a.limit)
        if not s["sayi"]:
            print("BULUNAMADI: kalıp kitaplıkta aynen geçmiyor.")
            return 3
        print(f"GEÇİYOR: {s['kitap_sayisi']} kitap, {s['sayi']} sayfa")
        print("\n".join(s["yerler"]))
        return 0
    try:
        metin = a.belge.read_text(encoding="utf-8")
        cumleler = belge_cumleleri(metin)
    except (OSError, UnicodeError) as e:
        print(f"belge okunamadı: {e}", file=sys.stderr)
        return 2
    satirlar = dokum(parcalar, cumleler)
    yok = [s for s in satirlar if not s["sayi"]]
    print(f"{len(satirlar)} cümle · geçiyor {len(satirlar) - len(yok)} · bulunamadı {len(yok)}")
    for s in yok:
        print(f"  ? {s['cumle']}")
    yinelenen = yinelenen_hatalar(metin, duzeltmeler)
    for yanlis, dogru in yinelenen:
        print(f"  DÜZELTİLMİŞ HATA YİNELENDİ: {yanlis} → {dogru}")
    if a.rapor:
        try:
            rapor_yaz(a.belge.name, satirlar, a.rapor)
        except OSError as e:
            print(f"rapor yazılamadı: {e}", file=sys.stderr)
            return 2
        print(f"Rapor: {a.rapor}")
    return 3 if yok or yinelenen else 0


if __name__ == "__main__":
    raise SystemExit(main())
