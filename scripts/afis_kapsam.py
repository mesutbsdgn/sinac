"""Kaynak afişin editörce çıkarılan ölçütlerini HTML gövdesiyle karşılaştır."""
import hashlib
import json
import re
import unicodedata
from html.parser import HTMLParser

ELLE = ("anlam", "kirpma", "cozunurluk", "yerlesim", "ikonlar")


def duz(s):
    return " ".join(unicodedata.normalize("NFC", s).casefold().replace("’", "'").split())


def icerir(yazi, ifade):
    # 30 m², 130 m² içinde veya 2 min, 12 min içinde sayılmamalı.
    aranan = duz(ifade)
    desen = re.escape(aranan)
    if aranan[0].isdecimal():
        desen = r"(?<!\d)" + desen
    if aranan[-1].isdecimal():
        desen += r"(?!\d)"
    return re.search(desen, yazi) is not None


class Govde(HTMLParser):
    def __init__(self):
        super().__init__()
        self.acik = []
        self.ogeler = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        gizli = (tag in ("script", "style", "template", "head") or "hidden" in a
                 or bool(re.search(r"(display:none|visibility:hidden)", duz(a.get("style") or "").replace(" ", "")))
                 or bool(self.acik and self.acik[-1]["gizli"]))
        o = dict(tag=tag, sinif=(a.get("class") or "").split(), gizli=gizli,
                 parent=self.acik[-1] if self.acik else None, satir=self.getpos()[0], parca=[], resim=0)
        if not gizli:
            self.ogeler.append(o)
            if (tag == "img" and (a.get("src") or "").strip() and (a.get("alt") or "").strip()) or (
                    a.get("role") == "img" and (a.get("aria-label") or "").strip()):
                for ust in self.acik:
                    ust["resim"] += 1
        if tag not in "area base br col embed hr img input link meta param source track wbr".split():
            self.acik.append(o)

    def handle_endtag(self, tag):
        for i in range(len(self.acik)-1, -1, -1):
            if self.acik[i]["tag"] == tag:
                del self.acik[i:]
                return

    def handle_data(self, data):
        if self.acik and not self.acik[-1]["gizli"]:
            for o in self.acik:
                o["parca"].append(data)


def karsilastir(metin, profil):
    kurallar = profil["kurallar"]
    if not isinstance(kurallar, list) or not kurallar:
        raise ValueError("kurallar boş olamaz")
    p = Govde()
    p.feed(re.sub(r"\A---[ \t]*\n.*?\n---[ \t]*\n", lambda m: "\n"*m[0].count("\n"), metin, flags=re.S))
    p.close()
    bulgular = []
    for k in kurallar:
        sec = k["sec"]
        if not isinstance(sec, str) or not re.fullmatch(r"\.?[\w-]+(?: > \.?[\w-]+)?", sec):
            raise ValueError("sec etiket, .sınıf veya üst > alt olmalı")
        def eslesir(o, ad):
            return o is not None and (ad[1:] in o["sinif"] if ad.startswith(".") else o["tag"] == ad)
        ust, _, alt_sec = sec.rpartition(" > ")
        grup = [o for o in p.ogeler if eslesir(o, alt_sec)
                and (not ust or eslesir(o["parent"], ust))]
        def hata(kod, detay, o=None):
            bulgular.append(dict(kural="fr_kapsam_"+kod, duzey="HATA",
                                 satir=o["satir"] if o else None, mesaj=f"{k['ad']} · {detay}",
                                 oneri="Kaynakla karşılaştır ve ilgili bölümü düzelt.", ornek=sec))
        n = k.get("adet", 1)
        if type(n) is not int or not 1 <= n <= 10000 or not isinstance(k["ad"], str) or not k["ad"].strip():
            raise ValueError("ad ve 1–10000 arasında adet gerekli")
        if len(grup) != n:
            hata("adet", f"{sec} için {n} bekleniyor, {len(grup)} bulundu", next(iter(grup), None))
        satirlar = k.get("icerik", [[] for _ in range(n)])
        if not isinstance(satirlar, list) or len(satirlar) != n or any(
                not isinstance(d, list) or any(not isinstance(x, str) or not duz(x) for x in d) for d in satirlar):
            raise ValueError("icerik her öğe için bir ifade listesi içermeli")
        alt = k.get("resim", 0)
        if type(alt) is not int or alt < 0:
            raise ValueError("resim negatif olamaz")
        for i, (o, gereken) in enumerate(zip(grup, satirlar), 1):
            yazi = duz(" ".join(o["parca"]))
            eksik = [x for x in gereken if not icerir(yazi, x)]
            if eksik:
                hata("ifade", f"{i}. öğede bulunamadı · "+", ".join(eksik), o)
            if o["resim"] < alt:
                hata("gorsel", f"{i}. öğede {alt} açıklamalı görsel bekleniyor, {o['resim']} bulundu", o)
    return bulgular


def denetle(md, pdf, profil_yolu, metin):
    profil = json.loads(profil_yolu.read_text(encoding="utf-8"))
    bulgular = karsilastir(metin, profil)
    # Görsel inceleme, incelenen baskı ve kurallarla birlikte geçerlidir.
    oz = hashlib.sha256()
    for dosya in (md, profil_yolu, pdf):
        if dosya.is_file():
            oz.update(hashlib.sha256(dosya.read_bytes()).digest())
    kimlik = oz.hexdigest()
    kayit = md.with_suffix(".inceleme.json")
    elle = json.loads(kayit.read_text(encoding="utf-8")) if kayit.is_file() else {}
    guncel = pdf.is_file() and elle.get("kimlik") == kimlik
    bekleyen = [x for x in ELLE if not guncel or not isinstance(elle.get(x), dict)
                or elle[x].get("uygun") is not True or not isinstance(elle[x].get("kanit"), str)
                or not elle[x]["kanit"].strip()]
    return dict(profil=str(profil_yolu), kimlik=kimlik, kural_sayisi=len(profil["kurallar"]),
                bulgular=bulgular, elle_bekleyen=bekleyen, kayit=str(kayit))
