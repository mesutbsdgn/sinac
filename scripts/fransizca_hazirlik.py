#!/usr/bin/env python3
"""Fransızca doküman hazırlığı ön-kontrol ve kaynak tarama yardımcısı (yalnız stdlib, ağ yok).

Asıl 8 boyutlu öğretim denetimi `ogretim_denetim.py` içindedir ve değiştirilmez.
Bu betik iki hazırlık görevini yürütür:
  1. Kaynak tarama (--ara): yeni belge açmadan önce proje ağacındaki mevcut ürünleri
     (_SISTEM/CIKTI-KAYDI, DERS-NOTLARI-DIZINI, KONU-INDEKSI, 08_SHOPIER-12-KITAP) salt okunur tarar.
  2. Taslak ön-kontrolü: Fransızca ev stili tuzaklarını (Fransızca büyük harfte Türkçe noktalı İ,
     frontmatter dil kodu biçimi, HTML div içinde markdown="1" eksiği, italik/em içinde **, çok satırlı kelime kıran CSS,
     kelime tablosuna sızan negatif girinti, boş diyalog rol hücresi, cevapsız .bos boşluğu, sınıf fişi ve
     Jeu de plateau yılan (serpantin) tahta sırası, günlük kanal sınırları ve iç etiket sızıntısı) denetler ve
     `ogretim_denetim.py --alan dil --dil fr` sonucunu ekler.

Kullanım:
  python3 scripts/fransizca_hazirlik.py --ara "parce que" [--proje-kok DIZIN] [--json]
  python3 scripts/fransizca_hazirlik.py BELGE.md [--kip otomatik|gunluk|pano|afis-rehber|oyun-afisi|etkinlik-afisi|hikaye-oyunu|genel] [--pdf BELGE.pdf] [--kapsam PROFIL.json] [--yil YYYY] [--json]
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from html.parser import HTMLParser
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import afis_kapsam
import ogretim_denetim as od  # noqa: E402

KIPLER = ("otomatik", "gunluk", "pano", "afis-rehber", "oyun-afisi", "etkinlik-afisi", "hikaye-oyunu", "genel")

GUNLUK_SIMGELER = {"📊", "📌", "🪤", "📘", "🎧", "✍", "✅", "⬜", "🔊", "📈", "🎬"}

# Butik 12 e-kitap kalite katmanları (00-INCELEME-VE-KALITE-RAPORU.md)
SHOPIER_KATMAN = {
    "01": ("C", "dolgu/rehber — kural ve örnek kaynağı olarak kullanma"),
    "02": ("B", "yardımcı — ham PDF'te çekim hatası var, yalnız onarılmış .md kullan"),
    "03": ("A", "pratik diyalog ve senaryo kaynağı (A1-A2)"),
    "04": ("A", "pratik diyalog ve senaryo kaynağı (B1-B2)"),
    "05": ("A", "deyim ve günlük kalıp kaynağı (A1-C2)"),
    "06": ("C", "dolgu/rehber — kural ve örnek kaynağı olarak kullanma"),
    "07": ("A", "kısa öykü ve okuma soruları kaynağı (A1-B2)"),
    "08": ("B", "yardımcı kelime/örnek tablosu"),
    "09": ("C", "dolgu/rehber — yalnız konuşma/yazma senaryo başlıkları fikir verir"),
    "10": ("B", "yardımcı — yüzeysel özet, teyitsiz kural alma"),
    "11": ("A", "şarkı ve dinleme çalışma kâğıdı kaynağı"),
    "12": ("A", "şarkı ve dinleme çalışma kâğıdı kaynağı"),
}

# Fransızca büyük harfli sözcüklerde Türkçe noktalı İ (U+0130) desenleri (2248 belgelik derlemde 0 Türkçe yanlış alarm)
FR_HARF = r"A-ZÀÂÇÉÈÊËÎÏÔÙÛÜŒÆİ"
FR_NOKTALI_I_KESIN = re.compile(
    rf"\b(?=[{FR_HARF}]*İ)(?![{FR_HARF}]*[ĞŞ])(?:"
    rf"(?=[{FR_HARF}]*[ÉÈÊËÀÙŒÆQWX])[{FR_HARF}]{{3,}}"
    rf"|(?=[{FR_HARF}]*(?:(?<![ÜE])PH|TH|EAU|Oİ|AİSO|OİSO|Uİ|İEU|GUE|TİON|SİON))[{FR_HARF}]{{4,}}"
    rf"|[{FR_HARF}]{{3,}}(?:İFS|İVES|İONS|İERS|İLES|İNES|İTES|İCLE|İCLES|İRE|İRES|İER)"
    rf")\b"
    rf"|\b(?:L|D|QU|J|N|S|C|M|T)['’]İ[{FR_HARF}]{{2,}}\b"
    r"|\b(?:AVOİR|FAİRE|SAVOİR|POUVOİR|VOULOİR|DEVOİR|VENİR|PARTİR|SORTİR|DORMİR|FİNİR|CHOİSİR"
    r"|BOİRE|VOİR|LİRE|DİRE|SUİS|FAİS|FAİT|FİCHE|VİE|SİMPLE|İNFİNİTİF|PARTİCİPE|PLURİEL"
    r"|SİNGULİER|MASCULİN|FÉMİNİN|PRÉFÉRER|HABİTER|ARTİCLE|ADJECTİF|PARTİTİF|POSSESSİF"
    r"|DİALOGUE|PRONONCİATİON|CONJUGAİSON|IMPARFAİT|İMPARFAİT|IMPÉRATİF|İMPÉRATİF|SUBJONCTİF|CONDİTİONNEL)\b"
)

CSS_KELIME_KIRMA = re.compile(r"(?:overflow-wrap\s*:\s*anywhere|word-break\s*:\s*break-all)", re.I | re.S)
ITALIK_YILDIZ = re.compile(r"<(i|em)\b[^>]*>[^<\n]*\*\*[^*\n]+\*\*[^<\n]*</\1>", re.I)
IC_ETIKET = re.compile(
    r"\b(?:Cahier\s+s\.\s*\d+|Livre\s+s\.\s*\d+|Leçon\s+\d+|Doc\.\s*\d+|Pano\s+\d{1,2}\b|Gramer\s+\d{1,2}\b)"
)
EMOJI_ADAY = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def _norm(metin: str) -> str:
    s = metin.replace("ı", "i").replace("İ", "i")
    s = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in s if not unicodedata.combining(ch)).lower()


def _sozcukler(metin: str) -> list[str]:
    return [w for w in re.split(r"[^a-z0-9]+", _norm(metin)) if len(w) >= 2]


def kaynak_ara(proje_kok: Path, sorgu: str, limit: int = 20) -> dict:
    """Fransızca proje ağacında salt okunur konu/belge taraması yapar."""
    aranan = _sozcukler(sorgu)
    sonuc = {
        "sorgu": sorgu,
        "anahtarlar": aranan,
        "cikti_kaydi": [],
        "ders_notlari": [],
        "konu_indeksi": [],
        "butik_kitaplar": [],
    }
    if not aranan:
        return sonuc

    kisa_durak = {"ve", "ile", "bir", "icin", "de", "da", "le", "la", "les", "un", "une", "des", "du", "que", "qui", "et"}
    anlamli = [k for k in aranan if k not in kisa_durak]
    etkin_aranan = anlamli if anlamli else aranan
    desenler = [
        re.compile(rf"\b{re.escape(k)}" if len(k) >= 4 else rf"\b{re.escape(k)}\b")
        for k in etkin_aranan
    ]

    def eslesme_puani(metin: str) -> int:
        n = _norm(metin)
        return sum(1 for d in desenler if d.search(n))

    # 1. _SISTEM/CIKTI-KAYDI.json veya .md
    kayit_json = proje_kok / "_SISTEM" / "CIKTI-KAYDI.json"
    kayit_md = proje_kok / "_SISTEM" / "CIKTI-KAYDI.md"
    if kayit_json.is_file():
        try:
            veri = json.loads(kayit_json.read_text(encoding="utf-8"))
            for b in veri.get("belgeler", []):
                birlesik = f"{b.get('kaynak', '')} {b.get('baslik', '')} {b.get('icloud', '')}"
                p = eslesme_puani(birlesik)
                if p > 0:
                    sonuc["cikti_kaydi"].append({
                        "puan": p,
                        "kaynak": b.get("kaynak", ""),
                        "baslik": b.get("baslik", ""),
                        "tur": b.get("tur", ""),
                        "icloud": b.get("icloud", ""),
                    })
        except (OSError, json.JSONDecodeError):
            pass
    elif kayit_md.is_file():
        for satir in kayit_md.read_text(encoding="utf-8", errors="replace").splitlines():
            if not satir.startswith("| `"):
                continue
            hucre = [h.strip().strip("`") for h in satir.strip("|").split("|")]
            if len(hucre) >= 2:
                p = eslesme_puani(" ".join(hucre[:5]))
                if p > 0:
                    sonuc["cikti_kaydi"].append({
                        "puan": p,
                        "kaynak": hucre[0],
                        "baslik": hucre[1],
                        "tur": "",
                        "icloud": hucre[4] if len(hucre) > 4 else "",
                    })
    sonuc["cikti_kaydi"].sort(key=lambda x: (-x["puan"], x["kaynak"]))
    sonuc["cikti_kaydi"] = sonuc["cikti_kaydi"][:limit]

    # 2. _SISTEM/DERS-NOTLARI-DIZINI.md (bölüm başlıkları dahil)
    dizin_md = proje_kok / "_SISTEM" / "DERS-NOTLARI-DIZINI.md"
    if dizin_md.is_file():
        aktif_dosya = ""
        for satir in dizin_md.read_text(encoding="utf-8", errors="replace").splitlines():
            m_dosya = re.match(r"^###\s+`([^`]+)`", satir)
            if m_dosya:
                aktif_dosya = m_dosya.group(1)
                continue
            if aktif_dosya and satir.startswith("- "):
                p = eslesme_puani(satir)
                if p > 0:
                    sonuc["ders_notlari"].append({
                        "puan": p,
                        "dosya": aktif_dosya,
                        "bolum": satir[2:].strip(),
                    })
        sonuc["ders_notlari"].sort(key=lambda x: (-x["puan"], x["dosya"]))
        sonuc["ders_notlari"] = sonuc["ders_notlari"][:limit]

    # 3. KONU-INDEKSI.md
    konu_md = proje_kok / "KONU-INDEKSI.md"
    if konu_md.is_file():
        aktif_konu = ""
        kitaplar: list[str] = []
        for satir in konu_md.read_text(encoding="utf-8", errors="replace").splitlines():
            if satir.startswith("## "):
                if aktif_konu and eslesme_puani(aktif_konu) > 0:
                    sonuc["konu_indeksi"].append({"konu": aktif_konu, "kaynaklar": kitaplar[:5]})
                aktif_konu = satir[3:].strip()
                kitaplar = []
            elif aktif_konu and satir.startswith("| ") and not satir.startswith("| Kitap") and not satir.startswith("|---"):
                parca = [h.strip() for h in satir.strip("|").split("|")]
                if len(parca) >= 2:
                    kitaplar.append(f"{parca[0]} (s. {parca[1]})")
        if aktif_konu and eslesme_puani(aktif_konu) > 0:
            sonuc["konu_indeksi"].append({"konu": aktif_konu, "kaynaklar": kitaplar[:5]})
        sonuc["konu_indeksi"] = sonuc["konu_indeksi"][:limit]

    # 4. KITAPLIK/08_SHOPIER-12-KITAP/
    butik_dizin = proje_kok / "KITAPLIK" / "08_SHOPIER-12-KITAP"
    if butik_dizin.is_dir():
        for md in sorted(butik_dizin.glob("*.md")):
            if md.name.startswith("00-"):
                continue
            no = md.name[:2]
            katman, uyari = SHOPIER_KATMAN.get(no, ("?", "katman bilinmiyor"))
            baslik_eslesme = []
            p_ad = eslesme_puani(md.stem)
            for i, s in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if s.startswith("#"):
                    p_s = eslesme_puani(s)
                    if p_s > 0:
                        baslik_eslesme.append(f"satır {i}: {s.lstrip('#').strip()}")
                        if len(baslik_eslesme) >= 4:
                            break
            toplam_p = max(p_ad, 1 if baslik_eslesme else 0) + len(baslik_eslesme)
            if toplam_p > 0:
                sonuc["butik_kitaplar"].append({
                    "dosya": f"KITAPLIK/08_SHOPIER-12-KITAP/{md.name}",
                    "katman": katman,
                    "not": uyari,
                    "eslesen_basliklar": baslik_eslesme,
                })
        sonuc["butik_kitaplar"].sort(key=lambda x: (x["katman"], x["dosya"]))
    return sonuc


def _daire_sayi(karakter: str) -> int | None:
    kod = ord(karakter)
    if 0x2460 <= kod <= 0x2473:
        return kod - 0x2460 + 1
    if 0x3251 <= kod <= 0x325F:
        return kod - 0x3251 + 21
    return None


def kip_belirle(dosya_adi: str, meta: dict, govde: str, secim: str = "otomatik") -> str:
    if secim and secim != "otomatik":
        return secim
    ad_u = dosya_adi.upper()
    if re.match(r"^GUN-\d+\.MD$", ad_u) or "## 📊 Bugün" in govde:
        return "gunluk"
    tur = meta.get("tur", "").strip().lower()
    if meta.get("kip", "").strip().lower() == "hikaye-oyunu" or re.search(
        r'<div\b[^>]*\bclass=["\'](?:[^"\']*\s)?durak(?:\s[^"\']*)?["\']', govde, re.I
    ):
        return "hikaye-oyunu"
    if (
        re.search(r'<div\b[^>]*\bclass=["\'][^"\']*\b(?:sahne-ekran|ornek-bulten-kart)\b', govde, re.I)
        or "ETKINLIK-AFISI" in ad_u
        or "BULLETIN-AFISI" in ad_u
    ):
        return "etkinlik-afisi"
    if (
        re.search(r'<div\b[^>]*\bclass=["\'][^"\']*\b(?:yilan-satir|tahta-cerceve)\b', govde, re.I)
        or "OYUN-AFISI" in ad_u
        or "JEU-DE-PLATEAU" in ad_u
    ):
        return "oyun-afisi"
    if (
        "img.tahta" in govde
        or 'class="tahta"' in govde
        or "etkinlik/" in govde
        or re.search(r'<div\b[^>]*\bclass=["\'][^"\']*\bkartlar\b', govde, re.I)
        or "OYUN" in ad_u
        or "FIS-REHBER" in ad_u
        or "AFIS-REHBER" in ad_u
        or (tur == "alistirma" and "AFIS" in ad_u)
    ):
        return "afis-rehber"
    if tur == "pano" or meta.get("yon", "").strip().lower() == "yatay" or "PANO" in ad_u or "TEK-SAYFA" in ad_u:
        return "pano"
    return "genel"


def _maskele_yorum_ve_kod(metin: str, style_maskele: bool = True) -> list[str]:
    """Satır sayısını koruyarak HTML yorumlarını, kod çitlerini ve isteğe bağlı <style> bloklarını boşluklar."""
    kopya = metin
    kopya = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), kopya, flags=re.S)
    if style_maskele:
        kopya = re.sub(r"<style\b.*?</style>", lambda m: "\n" * m.group(0).count("\n"), kopya, flags=re.S | re.I)
    satirlar = kopya.splitlines()
    cikti = []
    cit = None
    for s in satirlar:
        m = re.match(r"^[ \t]{0,3}(`{3,}|~{3,})", s)
        if m:
            f = m.group(1)
            if cit is None:
                cit = f
            elif f[0] == cit[0] and len(f) >= len(cit):
                cit = None
            cikti.append("")
            continue
        cikti.append("" if cit else s)
    return cikti


TURKCEYE_OZGU = re.compile(r"[ğĞşŞıİ]")


class _HikayeAyristirici(HTMLParser):
    """Hikâye oyunu afişinde metnin durakta mı, silinebilir Türkçe katmanında (.tr) mı olduğunu izler."""

    BOS_ETIKET = {"img", "br", "hr", "meta", "input"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.yigin: list[tuple[str, set[str]]] = []
        self.metinler: list[tuple[int, str, bool, bool]] = []  # satır, metin, durakta, tr katmanında
        self.durak_nolari: list[tuple[int, str]] = []
        self.duraklar: list[list] = []  # [satır, alt metinli görsel var mı]

    def handle_starttag(self, etiket, ozellikler):
        oz = dict(ozellikler)
        siniflar = set((oz.get("class") or "").split())
        if "durak" in siniflar:
            self.duraklar.append([self.getpos()[0], False])
        if etiket == "img" and (oz.get("alt") or "").strip() and self._icinde("durak"):
            self.duraklar[-1][1] = True
        if etiket not in self.BOS_ETIKET:
            self.yigin.append((etiket, siniflar))

    def handle_endtag(self, etiket):
        for i in range(len(self.yigin) - 1, -1, -1):
            if self.yigin[i][0] == etiket:
                del self.yigin[i:]
                return

    def _icinde(self, sinif: str) -> bool:
        return any(sinif in s for _, s in self.yigin)

    def handle_data(self, veri):
        veri = veri.strip()
        if not veri:
            return
        satir = self.getpos()[0]
        if self._icinde("durak") and self._icinde("no"):
            self.durak_nolari.append((satir, veri))
        self.metinler.append((satir, veri, self._icinde("durak"), self._icinde("tr")))


def _hikaye_oyunu_denetle(meta: dict, gorunur: str, ofset: int, ekle) -> None:
    a = _HikayeAyristirici()
    a.feed(gorunur)
    okunus_istendi = meta.get("okunus", "").strip().lower() == "var"
    for satir, metin, durakta, trde in a.metinler:
        yer = satir + ofset
        if durakta and (trde or TURKCEYE_OZGU.search(metin)):
            ekle("fr_hikaye_orta_turkce", "UYARI", yer, "Oyun durağında Türkçe metin var; orta tahta yalnız Fransızca",
                 "Türkçeyi yan kutulara, class=\"tr\" içine taşı", metin)
        elif not durakta and not trde and TURKCEYE_OZGU.search(metin):
            ekle("fr_hikaye_turkce_katman", "UYARI", yer, "Silinebilir katman dışında Türkçe metin var",
                 "Metni class=\"tr\" içine al; yoksa --turkce yok onu kaldıramaz", metin)
        if not okunus_istendi and od.OKUNUS.search(metin):
            ekle("fr_hikaye_okunus", "UYARI", yer, "Afişte istenmeden okunuş yazılmış",
                 "Okunuşu kaldır; kullanıcı isterse ön bilgiye okunus: var yaz", metin)
    nolar = sorted(int(n) for _, n in a.durak_nolari if n.isdigit())
    if len(a.duraklar) > 12:
        ekle("fr_hikaye_durak_sayisi", "UYARI", None, f"{len(a.duraklar)} durak var; A4 yatayda en çok 12",
             "Durakları azalt; resim ve yazı büyük kalsın")
    if nolar != list(range(1, len(a.duraklar) + 1)):
        ekle("fr_hikaye_durak_sira", "UYARI", None, "Durak numaraları 1..N eksiksiz değil",
             "Her durağa tek ve ardışık numara ver")
    for satir, gorsel_var in a.duraklar:
        if not gorsel_var:
            ekle("fr_hikaye_gorsel", "UYARI", satir + ofset, "Durakta alt metinli büyük sahne görseli yok",
                 "Her durağa metinsiz bir sahne görseli ve alt metni ekle")


def hazirlik_denetle(metin: str, dosya_adi: str = "BELGE.md", kip: str = "otomatik") -> dict:
    """Fransızca hazırlık ve ev stili ön-kontrollerini çalıştırır (Sınaç çekirdeğine dokunmaz)."""
    meta, govde, ofset = od.on_bilgi(metin)
    etkin_kip = kip_belirle(dosya_adi, meta, govde, kip)
    bulgular: list[dict] = []

    def ekle(kural: str, duzey: str, satir: int | None, mesaj: str, oneri: str, ornek: str = "") -> None:
        bulgular.append({
            "kural": kural,
            "duzey": duzey,
            "satir": satir,
            "mesaj": mesaj,
            "oneri": oneri,
            "ornek": ornek,
        })

    # 1. Frontmatter tamlığı ve dil etiketi biçimi
    eksik_fm = [a for a in ("baslik", "tur") if not meta.get(a, "").strip()]
    if etkin_kip in ("pano", "afis-rehber", "oyun-afisi", "etkinlik-afisi", "hikaye-oyunu") and not meta.get("yon", "").strip():
        eksik_fm.append("yon")
    if eksik_fm:
        ekle(
            "fr_on_bilgi_eksik",
            "UYARI",
            1,
            f"Frontmatter'da eksik alanlar: {', '.join(eksik_fm)}",
            "baslik, tur ve pano/afişte yon (yatay/dikey) alanlarını ekle",
        )
    dil_ham = meta.get("dil", "").strip()
    if dil_ham:
        dil_aday = dil_ham.lower()
        if dil_aday not in od.DIL:
            parca = [x for x in re.split(r"[-/+,\s]+", dil_aday) if x and x != "tr"]
            dil_aday = parca[0] if len(parca) == 1 and parca[0] in od.DIL else ""
        if dil_aday != "fr":
            ekle(
                "fr_dil_etiketi_bicimi",
                "UYARI",
                1,
                f"Frontmatter 'dil: {dil_ham}' Sınaç ISO kodu biçiminde değil (--dil verilmezse Sınaç hata döndürür)",
                "dil: fr (veya tr-fr) kullan ya da alanı kaldır",
                dil_ham,
            )

    tam_satirlar = metin.splitlines()
    gorunur_satirlar = _maskele_yorum_ve_kod(metin, style_maskele=True)
    gorunur_metin = "\n".join(gorunur_satirlar)

    # 2. <style> içinde kelime kıran CSS (çok satırlı dahil) ve kelime tablosuna (.kw) sızan negatif text-indent
    yorumsuz_stilli = _maskele_yorum_ve_kod(metin, style_maskele=False)
    yorumsuz_metin = "\n".join(yorumsuz_stilli)
    stil_bloklari = list(re.finditer(r"<style\b[^>]*>(.*?)</style>", yorumsuz_metin, re.I | re.S))
    for m_st in stil_bloklari:
        st_icerik = m_st.group(1)
        for m_css in CSS_KELIME_KIRMA.finditer(st_icerik):
            css_satir = yorumsuz_metin.count("\n", 0, m_st.start(1) + m_css.start()) + 1
            ornek_css = re.sub(r"\s+", " ", m_css.group(0)).strip()
            ekle(
                "fr_css_kelime_kirma",
                "UYARI",
                css_satir,
                f"Tabloda kelimeyi harf harf bölen CSS ({ornek_css})",
                "overflow-wrap: normal; word-break: normal; hyphens: none kullan",
                ornek_css,
            )

    if re.search(r'<table\b[^>]*\bclass=["\'][^"\']*\bkw\b', gorunur_metin, re.I):
        kw_sifirlama = False
        negatif_o_satir: int | None = None
        for m_st in stil_bloklari:
            st_icerik = m_st.group(1)
            if re.search(r"table\.kw\b[^{]*\{[^}]*text-indent\s*:\s*0", st_icerik, re.I | re.S):
                kw_sifirlama = True
            m_neg = re.search(r"(?<![\w-])\.o\b[^{]*\{[^}]*text-indent\s*:\s*-[0-9.]", st_icerik, re.I | re.S)
            if m_neg and negatif_o_satir is None:
                negatif_o_satir = yorumsuz_metin.count("\n", 0, m_st.start(1) + m_neg.start()) + 1
        if negatif_o_satir is not None and not kw_sifirlama:
            ekle(
                "fr_kw_negatif_girinti",
                "UYARI",
                negatif_o_satir,
                "'.o' sınıfındaki negatif text-indent, table.kw kelime tablosunda sıfırlanmamış (okunuş sütunu sola kayar)",
                "table.kw td { width: auto !important; text-indent: 0 !important; } kuralını ekle",
            )

    # 3. Görünür satırlarda noktalı büyük İ, italik içi **, iç etiket sızıntısı ve günlük kanal sınırları
    kural_blok_sayisi = 0
    izinsiz_simgeler: list[tuple[int, str]] = []
    for idx, s in enumerate(gorunur_satirlar, 1):
        if idx <= ofset or not s.strip():
            continue
        for m_i in FR_NOKTALI_I_KESIN.finditer(s):
            ekle(
                "fr_buyuk_i_noktali",
                "HATA",
                idx,
                f"Fransızca büyük harfli sözcükte Türkçe noktalı 'İ': {m_i.group(0)}",
                "Fransızcada büyük noktalı İ yoktur; I, Î veya Ï kullan (ör. AVOIR, FAIRE, ACTIVITÉ)",
                m_i.group(0),
            )
        for m_it in ITALIK_YILDIZ.finditer(s):
            ekle(
                "fr_italik_icinde_yildiz",
                "UYARI",
                idx,
                "HTML <i>/<em> etiketi içinde Markdown '**' vurgusu (PDF'te ham yıldız kalır)",
                "<i> ve <em> içinde ** yerine <b>…</b> kullan",
                m_it.group(0),
            )
        if etkin_kip in ("pano", "afis-rehber", "oyun-afisi", "etkinlik-afisi", "hikaye-oyunu") and meta.get("tur", "").strip().lower() not in ("indeks", "kilavuz"):
            m_et = IC_ETIKET.search(s)
            if m_et:
                ekle(
                    "fr_ogrenci_etiket_sizintisi",
                    "UYARI",
                    idx,
                    f"Öğrenci metninde iç kaynak/sayfa etiketi görünüyor: '{m_et.group(0)}'",
                    "Kitap/sayfa/pano künyesini yalnız <!-- Kaynak: … --> HTML yorumunda tut",
                    m_et.group(0),
                )
        if etkin_kip == "gunluk":
            if re.match(r"^###\s+📌", s):
                kural_blok_sayisi += 1
            for m_em in EMOJI_ADAY.finditer(s):
                em = m_em.group(0)
                if em not in GUNLUK_SIMGELER:
                    izinsiz_simgeler.append((idx, em))

    if etkin_kip == "gunluk":
        if kural_blok_sayisi > 4:
            ekle(
                "fr_gunluk_kural_sayisi",
                "UYARI",
                None,
                f"Günlük belgede {kural_blok_sayisi} kural bloğu var (üst sınır 4)",
                "5+ kural bir günde oturmaz; günü ikiye böl",
            )
        if izinsiz_simgeler:
            ilk_satir, ilk_em = izinsiz_simgeler[0]
            ekle(
                "fr_gunluk_simge",
                "UYARI",
                ilk_satir,
                f"Günlük belgede 11 simgelik sözlük dışı emoji ({ilk_em}, toplam {len(izinsiz_simgeler)})",
                "Günlük kılavuzda yalnız 📊 📌 🪤 📘 🎧 ✍️ ✅ ⬜ 🔊 📈 🎬 kullan; süs simge koyma",
                ilk_em,
            )

    # 4. HTML <div ...> içinde markdown="1" olmadan Markdown başlık, tablo veya **kalın**
    # Not: Python-Markdown md_in_html eklentisinde dış <div> etiketinde markdown="1" yoksa,
    # içteki alt <div markdown="1"> etiketleri de işlenmez; dış kapsayıcı da işaretlenmelidir.
    div_ac = re.compile(r"<div\b([^>]*)>", re.I)
    i = ofset
    while i < len(gorunur_satirlar):
        s = gorunur_satirlar[i]
        m_div = div_ac.search(s)
        if m_div and "</div>" not in s[m_div.end():] and "markdown=" not in m_div.group(1).lower():
            ic_satirlar = []
            j = i + 1
            derinlik = 1
            while j < len(gorunur_satirlar) and derinlik > 0:
                sj = gorunur_satirlar[j]
                ac_say = len(div_ac.findall(sj))
                kapat_say = len(re.findall(r"</div\s*>", sj, re.I))
                derinlik += ac_say - kapat_say
                if derinlik > 0:
                    ic_satirlar.append((j + 1, sj))
                j += 1
            md_baslik = next(((no, st) for no, st in ic_satirlar if re.match(r"^\s*#{1,6}\s+\S", st)), None)
            md_tablo = next(((no, st) for no, st in ic_satirlar if re.match(r"^\s*\|.+\|", st)), None)
            md_kalin = next(((no, st) for no, st in ic_satirlar if re.search(r"\*\*[^*\n]+\*\*", re.sub(r"<[^>]+>", "", st))), None)
            bulunan = md_baslik or md_tablo or md_kalin
            if bulunan:
                ekle(
                    "fr_html_markdown_eksik",
                    "UYARI",
                    i + 1,
                    f"HTML <div> içinde Markdown başlık/tablo/vurgu var ama açılışta markdown=\"1\" yok (satır {bulunan[0]})",
                    "Dış ve iç kapsayıcı <div class=\"…\" markdown=\"1\"> yaz veya sayfa kırıcıyı <div class=\"…\"></div> tek satır kapat",
                    tam_satirlar[i].strip()[:80],
                )
        i += 1

    # 5. Diyalog/rol tablolarında (.rol, .dlg) boş ilk hücre ve cevapsız .bos boşlukları
    diyalog_desenleri = (
        re.compile(r'<table\b[^>]*\bclass=["\'][^"\']*\b(?:rol|dlg)\b[^"\']*["\'][^>]*>(.*?)</table>', re.I | re.S),
        re.compile(r'<div\b[^>]*\bclass=["\'][^"\']*\bdlg\b[^"\']*["\'][^>]*>(.*?)</div>', re.I | re.S),
    )
    gorulen_bos_satirlar: set[int] = set()
    for d_re in diyalog_desenleri:
        for m_blok in d_re.finditer(gorunur_metin):
            blok_bas = m_blok.start(1)
            for m_tr in re.finditer(r"<tr\b[^>]*>\s*<td\b[^>]*>(.*?)</td>", m_blok.group(1), re.I | re.S):
                hucre_ic = re.sub(r"<[^>]+>", "", m_tr.group(1)).replace("&nbsp;", " ").strip()
                if not hucre_ic:
                    tr_satir = gorunur_metin.count("\n", 0, blok_bas + m_tr.start()) + 1
                    if tr_satir not in gorulen_bos_satirlar:
                        gorulen_bos_satirlar.add(tr_satir)
                        ekle(
                            "fr_diyalog_rol_bos",
                            "UYARI",
                            tr_satir,
                            "Diyalog/rol tablosunda konuşmacı (ilk <td>) hücresi boş bırakılmış",
                            "Her satırda rol etiketini açıkça yaz (ör. 🩺 Doktor, 🤒 Hasta, 🙂 Sen)",
                        )

    m_bos = re.search(r'<span\b[^>]*\bclass=["\'][^"\']*\bbos\b', gorunur_metin, re.I)
    if m_bos and meta.get("tur", "").strip().lower() != "sinav":
        cevap_var = bool(
            re.search(r'\bclass=["\'][^"\']*\bcvp\b', gorunur_metin, re.I)
            or re.search(r"(?:^#+\s*.*cevap|<b>\s*cevap|\*\*cevap|corrig[ée])", gorunur_metin, re.I | re.M)
        )
        if not cevap_var:
            bos_satir = gorunur_metin.count("\n", 0, m_bos.start()) + 1
            ekle(
                "fr_bos_cevap_eksik",
                "UYARI",
                bos_satir,
                "Boşluk doldurma alanı (.bos) var ama cevap anahtarı (.cvp veya Cevap bölümü) bulunamadı",
                "Alıştırmanın altına .cvp şeridi veya ayrı Cevap Anahtarı bölümü ekle",
            )

    # 6. Sınıf fişi -> cevaplı çalışma rehberi (afis-rehber) yapısal ve serpantin sıra kontrolü
    if etkin_kip == "afis-rehber":
        eksik_bilesen = []
        if not re.search(r'\bclass=["\'][^"\']*\bkalip\b', gorunur_metin, re.I):
            eksik_bilesen.append(".kalip konuşma formülü kutusu")
        if not re.search(r'\bclass=["\'][^"\']*\bkart\b', gorunur_metin, re.I):
            eksik_bilesen.append(".kart kare cevap kartları")
        if not re.search(
            r'(?:\bclass=["\'][^"\']*\b(?:rol|dlg|diyalog|rolsayfa)\b|^#+\s+.*(?:rol|diyalog))',
            gorunur_metin,
            re.I | re.M,
        ):
            eksik_bilesen.append("rol diyaloğu bölümü (table.rol / .diyalog)")
        if eksik_bilesen:
            ekle(
                "fr_fis_bilesen_eksik",
                "UYARI",
                None,
                f"Sınıf fişi rehberinde eksik yapı bileşenleri: {', '.join(eksik_bilesen)}",
                "references/fransizca-afis.md §3 iskeletine göre .kalip, .kart ve rol diyaloğu bölümlerini tamamla",
            )

        kare_nolar: list[tuple[int, int, str]] = []
        for m_ust in re.finditer(
            r'<p\b[^>]*\bclass=["\'][^"\']*\bust\b[^"\']*["\'][^>]*>(.*?)</p>',
            gorunur_metin,
            re.I | re.S,
        ):
            ust_ham = m_ust.group(1)
            ust_satir = gorunur_metin.count("\n", 0, m_ust.start()) + 1
            rozetsiz = re.sub(
                r'<span\b[^>]*\bclass=["\'][^"\']*\btur\b[^"\']*["\'][^>]*>.*?</span>',
                " ",
                ust_ham,
                flags=re.I | re.S,
            )
            duz_ust = re.sub(r"<[^>]+>", " ", rozetsiz).strip()
            if not duz_ust:
                continue
            d_no = _daire_sayi(duz_ust[0])
            if d_no is not None:
                kare_nolar.append((ust_satir, d_no, ust_ham))
            else:
                m_rakam = re.match(r"^(\d{1,3})\b", duz_ust)
                if m_rakam:
                    kare_nolar.append((ust_satir, int(m_rakam.group(1)), ust_ham))

        if len(kare_nolar) >= 2:
            beklenen = 1
            for k_satir, k_no, k_ham in kare_nolar:
                if k_no != beklenen and "tahtada" not in k_ham.lower():
                    ekle(
                        "fr_fis_kare_sira",
                        "UYARI",
                        k_satir,
                        f"Fiş kart numaraları ardışık ilerlemiyor (beklenen {beklenen}, bulunan {k_no})",
                        f"Yılan (serpantin) sırasını 1..N numarala; baskı kayması varsa '{beklenen} (tahtada {k_no})' yaz",
                        str(k_no),
                    )
                    break
                beklenen = k_no + 1

    # 7. Arketip 3 — Görsel sınıf oyun afişi (Jeu de plateau / oyun-afisi) 5 bölge ve yılan akışı kontrolü
    if etkin_kip == "oyun-afisi":
        eksik_bolge = []
        if not re.search(r'\bclass=["\'][^"\']*\bkemer\b', gorunur_metin, re.I):
            eksik_bolge.append(".kemer üst başlık şeridi")
        if not re.search(r'\bclass=["\'][^"\']*\bkare\b', gorunur_metin, re.I):
            eksik_bolge.append(".kare oyun kareleri")
        if not re.search(r'<table\b[^>]*\bclass=["\'][^"\']*\b(?:kw|kel)\b', gorunur_metin, re.I):
            eksik_bolge.append("table.kw / table.kel sözlük sütunu")
        if not re.search(r'\bclass=["\'][^"\']*\b(?:dlg|rol|diyalog)\b', gorunur_metin, re.I):
            eksik_bolge.append("table.dlg / .diyalog örnek konuşma kutusu")
        if eksik_bolge:
            ekle(
                "fr_oyun_bolge_eksik",
                "UYARI",
                None,
                f"Oyun afişinde (Jeu de plateau) eksik bölgeler: {', '.join(eksik_bolge)}",
                "references/fransizca-afis.md §4.2 ve assets/fransizca-oyun-afisi-sablon.md 5 bölgeli şemasını uygula",
            )

        for satir_sira, m_ys in enumerate(
            re.finditer(r'<div\b([^>]*\bclass=["\'][^"\']*\byilan-satir\b[^"\']*["\'][^>]*)>', gorunur_metin, re.I),
            1,
        ):
            ters_var = bool(re.search(r"\bters\b", m_ys.group(1), re.I))
            ys_satir = gorunur_metin.count("\n", 0, m_ys.start()) + 1
            if satir_sira % 2 == 0 and not ters_var:
                ekle(
                    "fr_oyun_yilan_sira",
                    "UYARI",
                    ys_satir,
                    f"Yılan tahtanın {satir_sira}. satırında '.ters' (sağdan sola kıvrım) sınıfı eksik",
                    "Çift numaralı satırlarda <div class=\"yilan-satir ters\"> kullanarak akışı sağdan sola çevir",
                )
                break
            if satir_sira % 2 == 1 and ters_var:
                ekle(
                    "fr_oyun_yilan_sira",
                    "UYARI",
                    ys_satir,
                    f"Yılan tahtanın tek numaralı ({satir_sira}.) satırına '.ters' sınıfı verilmiş",
                    "Tek numaralı satırlar soldan sağa akar; '.ters' yalnız çift numaralı satırlara verilir",
                )
                break

        tahta_nolar: list[tuple[int, int]] = []
        for m_no in re.finditer(
            r'<div\b[^>]*\bclass=["\'][^"\']*\bno\b[^"\']*["\'][^>]*>(.*?)</div>',
            gorunur_metin,
            re.I | re.S,
        ):
            no_satir = gorunur_metin.count("\n", 0, m_no.start()) + 1
            etiketsiz = re.sub(
                r'<span\b[^>]*\bclass=["\'][^"\']*\betiket\b[^"\']*["\'][^>]*>.*?</span>',
                " ",
                m_no.group(1),
                flags=re.I | re.S,
            )
            duz_no = re.sub(r"<[^>]+>", " ", etiketsiz).strip()
            if not duz_no:
                continue
            d_sayi = _daire_sayi(duz_no[0])
            if d_sayi is not None:
                tahta_nolar.append((no_satir, d_sayi))
            else:
                m_rk = re.match(r"^(\d{1,3})\b", duz_no)
                if m_rk:
                    tahta_nolar.append((no_satir, int(m_rk.group(1))))
        if len(tahta_nolar) >= 2:
            beklenen_no = 1
            for t_satir, t_no in tahta_nolar:
                if t_no != beklenen_no:
                    ekle(
                        "fr_oyun_yilan_sira",
                        "UYARI",
                        t_satir,
                        f"Oyun tahtası kare numaraları ardışık değil (beklenen {beklenen_no}, bulunan {t_no})",
                        "Kaynakta tüm kareleri 1..N doğal sırayla yaz; sağdan sola dönüşü .yilan-satir.ters ile yap",
                        str(t_no),
                    )
                    break
                beklenen_no = t_no + 1

    if etkin_kip == "hikaye-oyunu":
        # ön bilgi Türkçedir; satır sayısı korunarak taramadan çıkarılır
        on = re.match(r"\A---\r?\n.*?\r?\n---[ \t]*\r?\n", gorunur_metin, re.S)
        tuval = gorunur_metin
        if on:
            tuval = "\n" * on.group(0).count("\n") + gorunur_metin[on.end():]
        _hikaye_oyunu_denetle(meta, tuval, 0, ekle)  # tuval satır sayısını korur

    # 8. Arketip 3B — İllüstrasyonlu tematik sözlü etkinlik/harita afişi (Activité orale XL / etkinlik-afisi)
    if etkin_kip == "etkinlik-afisi":
        eksik_etk = []
        if not re.search(r'\bclass=["\'][^"\']*\bkemer\b', gorunur_metin, re.I):
            eksik_etk.append(".kemer üst başlık şeridi")
        if not re.search(r'\bclass=["\'][^"\']*\bsahne-ekran\b', gorunur_metin, re.I):
            eksik_etk.append(".sahne-ekran tematik merkez sahne/harita")
        if not re.search(r'\bclass=["\'][^"\']*\byapi-notu\b', gorunur_metin, re.I):
            eksik_etk.append(".yapi-notu konuşma akış (Structure 1..N) notu")
        if not re.search(r'<table\b[^>]*\bclass=["\'][^"\']*\b(?:kw|kel)\b', gorunur_metin, re.I):
            eksik_etk.append("table.kw / table.kel sözlük bölümü")
        if not re.search(r'\bclass=["\'][^"\']*\b(?:ornek-bulten|dlg|rol|diyalog)\b', gorunur_metin, re.I):
            eksik_etk.append(".ornek-bulten / çözülmüş örnek metin")
        if eksik_etk:
            ekle(
                "fr_etkinlik_bolge_eksik",
                "UYARI",
                None,
                f"Tematik sözlü etkinlik afişinde eksik bölgeler: {', '.join(eksik_etk)}",
                "assets/fransizca-etkinlik-afisi-sablon.md (Activité orale XL) 5 bölgeli şemasını uygula",
            )

        adim_nolar: list[tuple[int, int]] = []
        for m_yn in re.finditer(
            r'<span\b[^>]*\bclass=["\'][^"\']*\byapi-no\b[^"\']*["\'][^>]*>(.*?)</span>',
            gorunur_metin,
            re.I | re.S,
        ):
            yn_satir = gorunur_metin.count("\n", 0, m_yn.start()) + 1
            yn_ic = re.sub(r"<[^>]+>", "", m_yn.group(1)).strip()
            if yn_ic.isdigit():
                adim_nolar.append((yn_satir, int(yn_ic)))
        if len(adim_nolar) >= 2:
            beklenen_adim = 1
            for a_satir, a_no in adim_nolar:
                if a_no != beklenen_adim:
                    ekle(
                        "fr_etkinlik_adim_sira",
                        "UYARI",
                        a_satir,
                        f"Konuşma yapısı (.yapi-notu) adım numaraları ardışık değil (beklenen {beklenen_adim}, bulunan {a_no})",
                        "Structure notundaki adımları 1..N ardışık numarala",
                        str(a_no),
                    )
                    break
                beklenen_adim = a_no + 1

    return {
        "kip": etkin_kip,
        "bulgular": bulgular,
        "hata_sayisi": sum(1 for b in bulgular if b["duzey"] == "HATA"),
        "uyari_sayisi": sum(1 for b in bulgular if b["duzey"] == "UYARI"),
    }


def yazdir_ara(sonuc: dict) -> None:
    print(f"🔎 Fransızca kaynak taraması: «{sonuc['sorgu']}»")
    toplam = (
        len(sonuc["cikti_kaydi"])
        + len(sonuc["ders_notlari"])
        + len(sonuc["konu_indeksi"])
        + len(sonuc["butik_kitaplar"])
    )
    if toplam == 0:
        print("  Eşleşen mevcut belge bulunamadı (yeni belge açılabilir).")
        return
    if sonuc["cikti_kaydi"]:
        print(f"  • Çıktı kaydı ({len(sonuc['cikti_kaydi'])} eşleşme — varsa yenisini açma, güncelle):")
        for x in sonuc["cikti_kaydi"][:8]:
            ek = f" [{x['tur']}]" if x["tur"] else ""
            print(f"    - {x['kaynak']}{ek}: {x['baslik']}")
    if sonuc["ders_notlari"]:
        print(f"  • Ders notu bölümleri ({len(sonuc['ders_notlari'])}):")
        for x in sonuc["ders_notlari"][:6]:
            print(f"    - {x['dosya']} → {x['bolum']}")
    if sonuc["konu_indeksi"]:
        print(f"  • Konu indeksi ({len(sonuc['konu_indeksi'])}):")
        for x in sonuc["konu_indeksi"][:5]:
            print(f"    - {x['konu']}: {'; '.join(x['kaynaklar'][:3])}")
    if sonuc["butik_kitaplar"]:
        print(f"  • PDF butiği / 08_SHOPIER-12-KITAP ({len(sonuc['butik_kitaplar'])}):")
        for x in sonuc["butik_kitaplar"][:6]:
            print(f"    - [Katman {x['katman']}] {x['dosya']} ({x['not']})")


def yazdir_denetim(ad: str, haz: dict, sinac: dict) -> None:
    isaret = {"HATA": "⛔", "UYARI": "⚠"}
    print(f"🇫🇷 Fransızca Hazırlık Ön-Kontrolü: {ad} · kip: {haz['kip']} "
          f"· ön-kontrol: {haz['hata_sayisi']} HATA, {haz['uyari_sayisi']} UYARI")
    for b in haz["bulgular"]:
        yer = f"satır {b['satir']} · " if b["satir"] else ""
        print(f"  {isaret[b['duzey']]} {b['duzey']} · {yer}{b['mesaj']} → {b['oneri']}  [{b['kural']}]")
    print(f"  ── Sınaç 8 boyut özeti (alan: {sinac['alan_adi']}, dil: {sinac['dil']}) ──")
    print(f"  Çekirdek karar: {sinac['karar']} · {sinac['toplam']}/{sinac['azami']} ({sinac['olculen_boyut']}/8 boyut ölçüldü)")
    for x in sinac["bulgular"][:8]:
        yer = f"satır {x['satir']} · " if x.get("satir") else ""
        print(f"  [{x['duzey']}] {yer}{x['boyut']}: {x['mesaj']}  [{x['kural']}]")


def main(argv: list[str]) -> int:
    arg = {
        "ara": None,
        "proje_kok": ".",
        "kip": "otomatik",
        "kapsam": None,
        "pdf": None,
        "yil": None,
        "json": False,
    }
    dosyalar: list[str] = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--proje-kok", "--kip", "--pdf", "--yil", "--kapsam"):
            if i + 1 >= len(argv):
                print(f"{a} değer ister", file=sys.stderr)
                return 2
            arg[a[2:].replace("-", "_")] = argv[i + 1]
            i += 2
            continue
        if a == "--ara":
            parcalar = []
            i += 1
            while i < len(argv) and not argv[i].startswith("--"):
                parcalar.append(argv[i])
                i += 1
            if not parcalar:
                print("--ara sorgu sözcüğü ister", file=sys.stderr)
                return 2
            arg["ara"] = " ".join(parcalar)
            continue
        if a == "--json":
            arg["json"] = True
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        elif a.startswith("--"):
            print(f"bilinmeyen seçenek: {a}", file=sys.stderr)
            return 2
        else:
            dosyalar.append(a)
        i += 1

    if arg["ara"] is not None:
        kok = Path(arg["proje_kok"])
        if not kok.is_dir():
            print(f"proje kökü bulunamadı: {kok}", file=sys.stderr)
            return 2
        sonuc = kaynak_ara(kok, arg["ara"])
        if arg["json"]:
            print(json.dumps(sonuc, ensure_ascii=False, indent=1))
        else:
            yazdir_ara(sonuc)
        return 0

    if len(dosyalar) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    if arg["kip"] not in KIPLER:
        print(f"geçersiz --kip: {arg['kip']} ({', '.join(KIPLER)})", file=sys.stderr)
        return 2
    if arg["yil"] and not re.fullmatch(r"\d{4}", arg["yil"]):
        print("--yil YYYY olmalı", file=sys.stderr)
        return 2

    md = Path(dosyalar[0])
    if not md.is_file():
        print(f"dosya yok: {md}", file=sys.stderr)
        return 2
    try:
        metin = md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"dosya UTF-8 değil: {md}", file=sys.stderr)
        return 2
    if not metin.strip():
        print(f"boş belge: {md}", file=sys.stderr)
        return 2

    pdf = Path(arg["pdf"]) if arg["pdf"] else md.with_suffix(".pdf")
    if arg["pdf"] and not pdf.is_file():
        print(f"PDF yok: {pdf}", file=sys.stderr)
        return 2

    olcum, pdf_metin, pdf_olculemedi = None, None, False
    if pdf.is_file():
        olcum = od.pdf_olc(pdf)
        if olcum is None:
            pdf_olculemedi = True
        elif olcum.get("metin_var"):
            r = subprocess.run(
                ["pdftotext", "-enc", "UTF-8", "-layout", str(pdf), "-"],
                capture_output=True,
                encoding="utf-8",
                errors="replace",
            )
            pdf_metin = r.stdout if r.returncode == 0 else None

    haz = hazirlik_denetle(metin, md.name, arg["kip"])
    yil = int(arg["yil"]) if arg["yil"] else None
    sinac = od.denetle(metin, olcum, "dil", "fr", yil, pdf_metin, pdf_olculemedi)
    profil = Path(arg["kapsam"]) if arg["kapsam"] else md.with_suffix(".kapsam.json")
    kapsam = None
    zorunlu = od.on_bilgi(metin)[0].get("kapsam", "").strip().lower() == "zorunlu"
    if zorunlu or arg["kapsam"] or profil.is_file():
        try:
            kapsam = afis_kapsam.denetle(md, pdf, profil, metin)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            print(f"Kapsam profili veya inceleme kaydı okunamadı: {exc}", file=sys.stderr)
            return 2
        haz["bulgular"].extend(kapsam["bulgular"])
        haz["hata_sayisi"] += len(kapsam["bulgular"])
    karar = sinac["karar"]
    if haz["hata_sayisi"]:
        karar = "yayına engel var"
    elif kapsam and kapsam["elle_bekleyen"] and karar == "tanımlı kapsamda uygun":
        karar = "karar için denetim eksik"
    birlesik = {"md": str(md), "hazirlik": haz, "sinac": sinac, "karar": karar, "kapsam": kapsam}
    if arg["json"]:
        print(json.dumps(birlesik, ensure_ascii=False, indent=1))
    else:
        yazdir_denetim(md.name, haz, sinac)

        if kapsam:
            print("  Bekleyen görsel ve içerik kontrolleri:", ", ".join(kapsam["elle_bekleyen"]) or "yok")
            print("  İnceleme kimliği:", kapsam["kimlik"])
        elif haz["kip"] in ("etkinlik-afisi", "oyun-afisi", "hikaye-oyunu", "pano"):
            print("  Kaynakla kapsam karşılaştırması ve görsel sadakat ölçülmedi.")
        print("  Birleşik karar:", karar)
    if karar == "yayına engel var":
        return 1
    if karar == "karar için denetim eksik":
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
