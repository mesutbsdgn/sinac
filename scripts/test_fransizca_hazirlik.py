#!/usr/bin/env python3
"""fransizca_hazirlik.py birim testleri (yalnız stdlib, ağ yok): python3 scripts/test_fransizca_hazirlik.py"""
from __future__ import annotations

import ast
import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
BURA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURA)
sys.path.insert(0, os.path.join(BURA, "tests"))
import fransizca_hazirlik as fh  # noqa: E402
import pdf_uret  # noqa: E402

TEMIZ_PANO = """---
baslik: "Ünite 1 — Kendini Tanıtma Panosu"
tur: "pano"
yon: yatay
hedef: "DELF-A1 konuşma ve yazma · kendini tanıtma"
denetim: "2026-12-01 gemini"
---

<!-- Kaynak: Livre s. 18 · Cahier s. 7 · Pano 05 · Leçon 4 -->

<style>
@page { margin: 8mm; }
table.kw td { overflow-wrap: normal; word-break: normal; hyphens: none; }
</style>

# 1. Cümle Şeması: KİM · FİİL · GERİSİ

<div class="sutun" markdown="1">

| Fransızca | Okunuş | Türkçe |
|---|---|---|
| Je m'appelle Ali. | /jö mapel ali/ | Adım Ali. |
| J'habite à Lyon. | /jabit a lyon/ | Lyon'da oturuyorum. |

</div>

<div class="sayfa2"></div>

# 2. Kendini dene

Türkçesine bak, Fransızcasını kapatıp söyle:
1. Adım Ali. → ____

<div class="cvp">1. <i>Je m'appelle <b>Ali</b>.</i></div>
"""


class FransizcaHazirlikTest(unittest.TestCase):
    def test_temiz_pano_sifir_bulgu_ve_uygun(self):
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "ORNEK-PANO.md"
            md.write_text(TEMIZ_PANO, encoding="utf-8")
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main([str(md), "--json"])
            self.assertEqual(rc, 0)
            cikti = json.loads(tampon.getvalue())
            self.assertEqual(cikti["hazirlik"]["kip"], "pano")
            self.assertEqual(cikti["hazirlik"]["bulgular"], [])
            self.assertEqual(cikti["sinac"]["karar"], "tanımlı kapsamda uygun")

    def test_fransizca_noktali_buyuk_i_yakalanir_turkce_korunur(self):
        metin = TEMIZ_PANO + "\n## KİM · FİİL · GERİSİ · İKİNCİ ÖNERİ · DİNLEME\n\n### AVOİR, FAİRE ve LES VERBES İRRÉGULİERS — FİCHE D'ACTİVİTÉ\n"
        s = fh.hazirlik_denetle(metin, "PANO.md", "pano")
        kurallar = [b["kural"] for b in s["bulgular"]]
        ornekler = {b["ornek"] for b in s["bulgular"] if b["kural"] == "fr_buyuk_i_noktali"}
        self.assertIn("fr_buyuk_i_noktali", kurallar)
        self.assertTrue({"AVOİR", "FAİRE", "İRRÉGULİERS", "FİCHE", "ACTİVİTÉ"}.issubset(ornekler))
        for tr_sozcuk in ("KİM", "FİİL", "GERİSİ", "İKİNCİ", "ÖNERİ", "DİNLEME"):
            self.assertNotIn(tr_sozcuk, ornekler)

    def test_noktali_buyuk_i_cli_hata_kodu_dondurur(self):
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "BOZUK.md"
            md.write_text(TEMIZ_PANO + "\nBaşlık: L'İNFİNİTİF ve AVOİR\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                rc = fh.main([str(md)])
            self.assertEqual(rc, 1)

    def test_html_div_markdown_eksigi_ve_italik_yildiz(self):
        bozuk = """---
baslik: "Deneme"
tur: "pano"
yon: yatay
---
<div class="sutun">

| Fransızca | Okunuş | Türkçe |
|---|---|---|
| Salut | /salü/ | Selam |

</div>

<p><i>Bonjour **mon** ami</i></p>
"""
        s = fh.hazirlik_denetle(bozuk, "PANO.md", "pano")
        kurallar = {b["kural"] for b in s["bulgular"]}
        self.assertIn("fr_html_markdown_eksik", kurallar)
        self.assertIn("fr_italik_icinde_yildiz", kurallar)

    def test_saf_html_tablo_markdown_1_istemez(self):
        saf_html = """---
baslik: "Deneme"
tur: "pano"
yon: yatay
---
<div class="sutun">
<table><tr><td><b>Salut</b></td><td>/salü/</td><td>Selam</td></tr></table>
</div>
"""
        s = fh.hazirlik_denetle(saf_html, "PANO.md", "pano")
        kurallar = {b["kural"] for b in s["bulgular"]}
        self.assertNotIn("fr_html_markdown_eksik", kurallar)

    def test_css_kelime_kirma_yakalanir(self):
        metin = TEMIZ_PANO.replace("overflow-wrap: normal;", "overflow-wrap: anywhere;")
        s = fh.hazirlik_denetle(metin, "PANO.md", "pano")
        self.assertIn("fr_css_kelime_kirma", {b["kural"] for b in s["bulgular"]})

    def test_ogrenci_etiket_sizintisi_gorunurde_uyarir_yorumda_susar(self):
        temiz = fh.hazirlik_denetle(TEMIZ_PANO, "PANO.md", "pano")
        self.assertNotIn("fr_ogrenci_etiket_sizintisi", {b["kural"] for b in temiz["bulgular"]})

        sizan = TEMIZ_PANO + "\nBakınız: Cahier s. 12 ve Pano 07 içindeki tablo.\n"
        kirli = fh.hazirlik_denetle(sizan, "PANO.md", "pano")
        self.assertIn("fr_ogrenci_etiket_sizintisi", {b["kural"] for b in kirli["bulgular"]})

    def test_gunluk_kip_kural_tavan_ve_simge_sozlugu(self):
        gunluk_temiz = """---
baslik: "Gün 07 — Bağlaçlar"
tur: "ders-notu"
---
## 📊 Bugün

### 📌 1. Kural
Je reste parce qu'il pleut. /jö rest pars kil plö/ Kalıyorum çünkü yağmur yağıyor.
🪤 Tuzak: sesli önünde kesme alır. 📘 Kitap s.12

### 📌 2. Kural
Il pleut, donc je reste. /il plö donk jö rest/ Yağmur yağıyor, bu yüzden kalıyorum.

## ✅ Kendini test et
1. Soru? (a) x (b) y
"""
        s_temiz = fh.hazirlik_denetle(gunluk_temiz, "gun-07.md")
        self.assertEqual(s_temiz["kip"], "gunluk")
        self.assertEqual(s_temiz["bulgular"], [])

        gunluk_fazla = gunluk_temiz + "\n### 📌 3. K\n### 📌 4. K\n### 📌 5. K\nHarika iş 🚀\n"
        s_fazla = fh.hazirlik_denetle(gunluk_fazla, "gun-07.md")
        kurallar = {b["kural"] for b in s_fazla["bulgular"]}
        self.assertIn("fr_gunluk_kural_sayisi", kurallar)
        self.assertIn("fr_gunluk_simge", kurallar)

    def test_on_bilgi_eksik_uyarisi(self):
        eksik = "# Başlıksız pano\n\nBonjour /bonjur/ Merhaba.\n"
        s = fh.hazirlik_denetle(eksik, "DENEME-PANO.md")
        self.assertEqual(s["kip"], "pano")
        self.assertIn("fr_on_bilgi_eksik", {b["kural"] for b in s["bulgular"]})

    def test_kaynak_ara_salt_okunur_ve_butik_katmanli(self):
        with tempfile.TemporaryDirectory() as d:
            kok = Path(d)
            (kok / "_SISTEM").mkdir()
            (kok / "KITAPLIK" / "08_SHOPIER-12-KITAP").mkdir(parents=True)
            (kok / "_SISTEM" / "CIKTI-KAYDI.json").write_text(
                json.dumps({
                    "belgeler": [
                        {"kaynak": "ODEV-MALADE.md", "baslik": "Je suis malade — Oyun Rehberi", "tur": "rehber", "icloud": ""},
                        {"kaynak": "SAYILAR.md", "baslik": "Sayılar 0-100", "tur": "pano", "icloud": ""},
                    ]
                }, ensure_ascii=False),
                encoding="utf-8",
            )
            (kok / "KONU-INDEKSI.md").write_text(
                "## Sebep bağlaçları (parce que, comme)\n\n| Kitap | Sayfa | Dosya |\n|---|---|---|\n| Fono | 238 | fono.md |\n",
                encoding="utf-8",
            )
            (kok / "KITAPLIK" / "08_SHOPIER-12-KITAP" / "03-Diyaloglarla-Fransizca-1-A1-A2.md").write_text(
                "# Diyaloglar\n## Doktorda: Je suis malade\n",
                encoding="utf-8",
            )
            (kok / "KITAPLIK" / "08_SHOPIER-12-KITAP" / "01-3-Aylik-Rehber.md").write_text(
                "# 3 Aylık Program\n## Malade motivasyon\n",
                encoding="utf-8",
            )
            onceki_dosyalar = sorted(str(p.relative_to(kok)) for p in kok.rglob("*"))
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main(["--ara", "malade", "parce", "--proje-kok", str(kok), "--json"])
            self.assertEqual(rc, 0)
            sonraki_dosyalar = sorted(str(p.relative_to(kok)) for p in kok.rglob("*"))
            self.assertEqual(onceki_dosyalar, sonraki_dosyalar)
            veri = json.loads(tampon.getvalue())
            self.assertEqual(veri["cikti_kaydi"][0]["kaynak"], "ODEV-MALADE.md")
            self.assertEqual(len(veri["konu_indeksi"]), 1)
            katmanlar = {Path(x["dosya"]).name[:2]: x["katman"] for x in veri["butik_kitaplar"]}
            self.assertEqual(katmanlar, {"03": "A", "01": "C"})

    def test_rehber_belgesinde_kisisel_yol_yok(self):
        rehber = Path(__file__).resolve().parent.parent / "references" / "fransizca-hazirlik.md"
        self.assertTrue(rehber.is_file())
        icerik = rehber.read_text(encoding="utf-8")
        self.assertNotIn("/Users/", icerik)
        self.assertNotIn("/Volumes/", icerik)

    def test_dil_etiketi_bicimi_uyarisi_ve_iso_gecerliligi(self):
        bozuk = TEMIZ_PANO.replace('tur: "pano"', 'tur: "pano"\ndil: "Fransizca - Turkce"')
        s_bozuk = fh.hazirlik_denetle(bozuk, "PANO.md", "pano")
        self.assertIn("fr_dil_etiketi_bicimi", {b["kural"] for b in s_bozuk["bulgular"]})

        for gecerli in ("fr", "tr-fr", "fr/tr"):
            temiz = TEMIZ_PANO.replace('tur: "pano"', f'tur: "pano"\ndil: "{gecerli}"')
            s_temiz = fh.hazirlik_denetle(temiz, "PANO.md", "pano")
            self.assertNotIn("fr_dil_etiketi_bicimi", {b["kural"] for b in s_temiz["bulgular"]})

    def test_ust_kapsayici_div_markdown_eksigi_ve_baslik(self):
        ic_ice_bozuk = """---
baslik: "Deneme"
tur: "pano"
yon: yatay
---
<div class="izgara iz3">
<div class="sutun" markdown="1">

| Fransızca | Okunuş | Türkçe |
|---|---|---|
| Salut | /salü/ | Selam |

</div>
</div>
"""
        s1 = fh.hazirlik_denetle(ic_ice_bozuk, "PANO.md", "pano")
        self.assertIn("fr_html_markdown_eksik", {b["kural"] for b in s1["bulgular"]})

        rolsayfa_bozuk = """---
baslik: "Deneme"
tur: "rehber"
yon: dikey
---
<div class="rolsayfa">

## 4. Rol Diyaloğu
</div>
"""
        s2 = fh.hazirlik_denetle(rolsayfa_bozuk, "REHBER.md", "genel")
        self.assertIn("fr_html_markdown_eksik", {b["kural"] for b in s2["bulgular"]})

        rolsayfa_temiz = """---
baslik: "Deneme"
tur: "rehber"
yon: dikey
---
<div class="rolsayfa"></div>

## 4. Rol Diyaloğu
"""
        s3 = fh.hazirlik_denetle(rolsayfa_temiz, "REHBER.md", "genel")
        self.assertNotIn("fr_html_markdown_eksik", {b["kural"] for b in s3["bulgular"]})

    def test_kw_negatif_girinti_ve_sifirlama(self):
        bozuk = """---
baslik: "Kelime Panosu"
tur: "pano"
yon: yatay
---
<style>
.o { padding-left: 5mm; text-indent: -5mm; }
</style>
<table class="kw"><tr><td class="f2">la gare</td><td class="o">/la gar/</td><td class="t">gar</td></tr></table>
"""
        s_bozuk = fh.hazirlik_denetle(bozuk, "PANO.md", "pano")
        self.assertIn("fr_kw_negatif_girinti", {b["kural"] for b in s_bozuk["bulgular"]})

        temiz = bozuk.replace("</style>", "table.kw td { width: auto !important; text-indent: 0 !important; }\n</style>")
        s_temiz = fh.hazirlik_denetle(temiz, "PANO.md", "pano")
        self.assertNotIn("fr_kw_negatif_girinti", {b["kural"] for b in s_temiz["bulgular"]})

    def test_diyalog_rol_bos_ve_bos_cevap_eksik(self):
        bozuk = """---
baslik: "Diyalog ve Alıştırma"
tur: "rehber"
yon: dikey
---
<table class="rol">
<tr><td class="kim">🩺 Doktor</td><td>Bonjour ! /bonjur/ Merhaba!</td></tr>
<tr><td class="kim"> </td><td>J'ai un rhume. /je ön rüm/ Nezleyim.</td></tr>
</table>
<p>1. Adım Ali → <span class="bos"></span> Ali.</p>
"""
        s_bozuk = fh.hazirlik_denetle(bozuk, "REHBER.md", "genel")
        kurallar = {b["kural"] for b in s_bozuk["bulgular"]}
        self.assertIn("fr_diyalog_rol_bos", kurallar)
        self.assertIn("fr_bos_cevap_eksik", kurallar)

        temiz = bozuk.replace('<td class="kim"> </td>', '<td class="kim">🤒 Hasta</td>') + '\n<div class="cvp">1. Je m\'appelle</div>\n'
        s_temiz = fh.hazirlik_denetle(temiz, "REHBER.md", "genel")
        self.assertEqual(s_temiz["bulgular"], [])

    def test_afis_rehber_bilesen_ve_serpantin_kare_sira(self):
        eksik_ve_kayik = """---
baslik: "Mission Santé"
tur: "rehber"
yon: dikey
---
<img class="tahta" src="etkinlik/oyun-tahtasi.jpg" alt="Oyun tahtası">
<div class="kartlar">
<div class="kart"><p class="ust">1 · Baş ağrısı</p></div>
<div class="kart"><p class="ust">2 · Su iç</p></div>
<div class="kart"><p class="ust">5 · Krem sür</p></div>
</div>
"""
        s_bozuk = fh.hazirlik_denetle(eksik_ve_kayik, "MISSION-OYUN.md")
        self.assertEqual(s_bozuk["kip"], "afis-rehber")
        kurallar = {b["kural"] for b in s_bozuk["bulgular"]}
        self.assertIn("fr_fis_bilesen_eksik", kurallar)
        self.assertIn("fr_fis_kare_sira", kurallar)

        onarilmis = """---
baslik: "Mission Santé"
tur: "rehber"
yon: dikey
---
<img class="tahta" src="etkinlik/oyun-tahtasi.jpg" alt="Oyun tahtası">
<div class="kalip">1. Sorun -> 2. Que faire ? -> 3. Öneri + parce que</div>
<div class="kartlar">
<div class="kart"><p class="ust">① Baş ağrısı</p></div>
<div class="kart"><p class="ust">② Su iç</p></div>
<div class="kart"><p class="ust"><span class="tur to">ÖNERİ</span>3 <span class="ok">(tahtada 5)</span> · Mets de la crème !</p></div>
</div>
<table class="rol"><tr><td class="kim">🩺 Doktor</td><td>Bonjour ! /bonjur/ Merhaba!</td></tr></table>
"""
        s_temiz = fh.hazirlik_denetle(onarilmis, "MISSION-OYUN.md")
        self.assertEqual(s_temiz["kip"], "afis-rehber")
        self.assertEqual(s_temiz["bulgular"], [])

    def test_hazir_sablonlar_sifir_bulgu_ve_uygun(self):
        kok = Path(__file__).resolve().parent.parent
        for sablon_ad, beklenen_kip in (
            ("fransizca-pano-sablon.md", "pano"),
            ("fransizca-fis-rehber-sablon.md", "afis-rehber"),
            ("fransizca-oyun-afisi-sablon.md", "oyun-afisi"),
            ("fransizca-etkinlik-afisi-sablon.md", "etkinlik-afisi"),
        ):
            yol = kok / "assets" / sablon_ad
            self.assertTrue(yol.is_file(), f"şablon eksik: {yol}")
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main([str(yol), "--json"])
            self.assertEqual(rc, 0, f"{sablon_ad} rc={rc}: {tampon.getvalue()}")
            veri = json.loads(tampon.getvalue())
            self.assertEqual(veri["hazirlik"]["kip"], beklenen_kip)
            self.assertEqual(veri["hazirlik"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["karar"], "tanımlı kapsamda uygun")

    @unittest.skipUnless(shutil.which("pdftotext") and shutil.which("pdfimages"), "Poppler eksik")
    def test_mission_sante_ornek_fis_rehberi_pdf_ile_8_boyut_tam_puan(self):
        kok = Path(__file__).resolve().parent.parent
        sablon_metin = (kok / "assets" / "fransizca-fis-rehber-sablon.md").read_text(encoding="utf-8")
        # Örnek afişten (Mission Santé) türetilen gerçekçi onarılmış kart ekleyerek doğrula
        ek_kart = (
            '<div class="sira">\n'
            '<div class="kart"><table><tr><td class="r"><img src="etkinlik/kare-03.jpg" alt="Kare 3 krem sürme önerisi görseli"></td><td>\n'
            '<p class="ust"><span class="tur to">ÖNERİ</span>3 <span class="ok">(tahtada 13, onarıldı)</span> · Mets de la crème !</p>\n'
            '<p class="an">🔑 la crème <span class="ok">/la krem/</span></p>\n'
            '<p>✍️ <b>Sen:</b> J\'ai mal aux pieds. Que faire ? <span class="ok">/je mal o piye · kö fer/</span> Ayaklarım ağrıyor. Ne yapmalıyım?</p>\n'
            '<p>✍️ <b>Arkadaşın:</b> Mets de la crème <span class="pq">parce que</span> tu marches beaucoup. '
            '<span class="ok">/me dö la krem pars kö tü marş boku/</span> Krem sür, çünkü çok yürüyorsun.</p>\n'
            '</td></tr></table></div>\n'
            '</div>\n</div>\n\n<div class="rolsayfa"></div>'
        )
        ornek_metin = sablon_metin.replace("</div>\n\n<div class=\"rolsayfa\"></div>", ek_kart, 1)
        with tempfile.TemporaryDirectory() as d:
            md_yol = Path(d) / "MISSION-SANTE-FIS-REHBER.md"
            pdf_yol = Path(d) / "MISSION-SANTE-FIS-REHBER.pdf"
            md_yol.write_text(ornek_metin, encoding="utf-8")
            pdf_yol.write_bytes(pdf_uret.pdf([pdf_uret.satirlar(11, 14), pdf_uret.satirlar(11, 12)]))
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main([str(md_yol), "--pdf", str(pdf_yol), "--json"])
            self.assertEqual(rc, 0, tampon.getvalue())
            veri = json.loads(tampon.getvalue())
            self.assertEqual(veri["hazirlik"]["kip"], "afis-rehber")
            self.assertEqual(veri["hazirlik"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["karar"], "tanımlı kapsamda uygun")
            if shutil.which("pdftotext") and shutil.which("pdffonts"):
                self.assertEqual(veri["sinac"]["olculen_boyut"], 8)
                self.assertEqual(veri["sinac"]["toplam"], 16)
                self.assertEqual(veri["sinac"]["azami"], 16)

    def test_python39_sozdizimi_uyumlulugu(self):
        for p in (
            Path(BURA) / "fransizca_hazirlik.py",
            Path(BURA) / "fransizca_afis_uret.py",
            Path(__file__).resolve(),
        ):
            ast.parse(p.read_text(encoding="utf-8"), filename=str(p), feature_version=(3, 9))

    def test_skill_on_bilgi_siniri_ve_depo_kisisel_yol_hijyeni(self):
        kok = Path(__file__).resolve().parent.parent
        skill_metin = (kok / "SKILL.md").read_text(encoding="utf-8")
        m_desc = re.search(r"^description:\s*(.+)$", skill_metin, re.M)
        self.assertIsNotNone(m_desc)
        desc = m_desc.group(1).strip().strip('"').strip("'")
        self.assertLessEqual(len(desc), 1024, f"SKILL.md description çok uzun: {len(desc)}")

        kontrol_dosyalari = [
            kok / "SKILL.md",
            kok / "README.md",
            kok / "README.en.md",
            kok / "docs" / "kanitlar.md",
            kok / "references" / "fransizca-hazirlik.md",
            kok / "references" / "fransizca-afis.md",
            kok / "assets" / "fransizca-pano-sablon.md",
            kok / "assets" / "fransizca-fis-rehber-sablon.md",
            kok / "assets" / "fransizca-oyun-afisi-sablon.md",
            kok / "assets" / "fransizca-etkinlik-afisi-sablon.md",
            kok / "scripts" / "fransizca_hazirlik.py",
            kok / "scripts" / "fransizca_afis_uret.py",
            kok / "scripts" / "tests" / "fransizca_karsi_ornekler.json",
        ]
        for p in kontrol_dosyalari:
            icerik = p.read_text(encoding="utf-8")
            self.assertNotIn("/Users/", icerik, f"Kişisel yol sızıntısı: {p.name}")
            self.assertNotIn("/Volumes/", icerik, f"Kişisel yol sızıntısı: {p.name}")

    def test_oyun_afisi_tum_gorsel_varliklari_mevcut(self):
        kok = Path(__file__).resolve().parent.parent
        for sablon_adi in ("fransizca-oyun-afisi-sablon.md", "fransizca-etkinlik-afisi-sablon.md"):
            sablon = (kok / "assets" / sablon_adi).read_text(encoding="utf-8")
            yollar = set(re.findall(r'(?:src=|url\()"?(afis-gorsel/[^"\')\s]+)"?', sablon))
            self.assertGreaterEqual(len(yollar), 12)
            for goreli in sorted(yollar):
                tam = kok / "assets" / goreli
                self.assertTrue(tam.is_file(), f"Eksik afiş görseli ({sablon_adi}): {goreli}")
                self.assertGreater(tam.stat().st_size, 500, f"Boş/bozuk afiş görseli: {goreli}")

    def test_hikaye_oyunu_sablonu_temiz_ve_sabotaj_yakalanir(self):
        kok = Path(__file__).resolve().parent.parent
        metin = (kok / "assets" / "fransizca-hikaye-oyunu-sablon.md").read_text(encoding="utf-8")

        def kurallar(m):
            s = fh.hazirlik_denetle(m, "FELIX.md")
            self.assertEqual(s["kip"], "hikaye-oyunu")
            return {b["kural"] for b in s["bulgular"]}

        self.assertEqual({k for k in kurallar(metin) if k.startswith("fr_hikaye")}, set())
        ilk = "<span>Dis ton prénom.</span>"
        self.assertIn(ilk, metin)
        sabotajlar = {
            "fr_hikaye_orta_turkce": metin.replace(ilk, "<span>Adını söyle, kısaca.</span>"),
            "fr_hikaye_okunus": metin.replace(ilk, "<span>Dis ton prénom. /di ton prenon/</span>"),
            "fr_hikaye_turkce_katman": metin.replace("<b>Je m’appelle…</b>", "<b>Je m’appelle…</b> Adım şudur"),
            "fr_hikaye_durak_sira": metin.replace('<span class="no">3</span>', '<span class="no">4</span>'),
            "fr_hikaye_gorsel": metin.replace('alt="Félix : Présente-toi !"', 'alt=""'),
            "fr_hikaye_durak_sayisi": metin.replace(
                '<div class="skor">', '<div class="durak"><span class="no">13</span></div><div class="skor">'
            ),
        }
        for kural, bozuk in sabotajlar.items():
            with self.subTest(kural=kural):
                self.assertNotEqual(bozuk, metin)
                self.assertIn(kural, kurallar(bozuk))

    def test_hikaye_oyunu_gorselleri_ve_turkce_silme_komutu(self):
        kok = Path(__file__).resolve().parent.parent
        yol = kok / "assets" / "fransizca-hikaye-oyunu-sablon.md"
        yollar = set(re.findall(r'(?:src=|url\()"?(hikaye-gorsel/[^"\')\s]+)', yol.read_text(encoding="utf-8")))
        self.assertEqual(len(yollar), 13)
        for goreli in yollar:
            self.assertTrue((kok / "assets" / goreli).is_file(), goreli)
        try:
            import markdown  # noqa: F401
        except ImportError:
            self.skipTest("markdown paketi yok")
        import fransizca_afis_uret as fa

        self.assertNotIn(fa.TURKCE_GIZLE, fa.md_den_html(yol)[1])
        self.assertIn(fa.TURKCE_GIZLE, fa.md_den_html(yol, "yok")[1])

    @unittest.skipUnless(shutil.which("pdftotext") and shutil.which("pdfimages"), "Poppler eksik")
    def test_etkinlik_afisi_sablon_pdf_ile_8_boyut_tam_puan(self):
        kok = Path(__file__).resolve().parent.parent
        sablon_metin = (kok / "assets" / "fransizca-etkinlik-afisi-sablon.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as d:
            md_yol = Path(d) / "MON-BULLETIN-ETKINLIK-AFISI.md"
            pdf_yol = Path(d) / "MON-BULLETIN-ETKINLIK-AFISI.pdf"
            md_yol.write_text(sablon_metin, encoding="utf-8")
            pdf_yol.write_bytes(pdf_uret.pdf([pdf_uret.satirlar(10, 14)]))
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main([str(md_yol), "--pdf", str(pdf_yol), "--json"])
            self.assertEqual(rc, 0, tampon.getvalue())
            veri = json.loads(tampon.getvalue())
            self.assertEqual(veri["hazirlik"]["kip"], "etkinlik-afisi")
            self.assertEqual(veri["hazirlik"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["karar"], "tanımlı kapsamda uygun")
            if shutil.which("pdftotext") and shutil.which("pdffonts"):
                self.assertEqual(veri["sinac"]["olculen_boyut"], 8)
                self.assertEqual(veri["sinac"]["toplam"], 16)
                self.assertEqual(veri["sinac"]["azami"], 16)

    def test_etkinlik_afisi_bolge_ve_adim_sirasi(self):
        bozuk = """---
baslik: "Mon Bulletin Météo"
tur: "pano"
yon: yatay
---
<div class="sahne-ekran">Harita</div>
<div class="yapi-notu">
<span class="yapi-no">1</span>
<span class="yapi-no">2</span>
<span class="yapi-no">4</span>
</div>
"""
        s_bozuk = fh.hazirlik_denetle(bozuk, "MON-BULLETIN-AFISI.md")
        self.assertEqual(s_bozuk["kip"], "etkinlik-afisi")
        kurallar = {b["kural"] for b in s_bozuk["bulgular"]}
        self.assertIn("fr_etkinlik_bolge_eksik", kurallar)
        self.assertIn("fr_etkinlik_adim_sira", kurallar)

        temiz = """---
baslik: "Mon Bulletin Météo"
tur: "pano"
yon: yatay
---
<div class="kemer"><h1>Bulletin</h1></div>
<div class="sahne-ekran">Harita</div>
<div class="ornek-bulten">Bonjour à tous ! /bonjur a tus/ Merhaba!</div>
<div class="yapi-notu"><span class="yapi-no">1</span><span class="yapi-no">2</span><span class="yapi-no">3</span></div>
<table class="kw"><tr><td>il pleut</td><td>/il plö/</td><td>yağmur</td></tr></table>
"""
        s_temiz = fh.hazirlik_denetle(temiz, "MON-BULLETIN-AFISI.md")
        self.assertEqual(s_temiz["kip"], "etkinlik-afisi")
        self.assertEqual(s_temiz["bulgular"], [])

    @unittest.skipUnless(shutil.which("pdftotext") and shutil.which("pdfimages"), "Poppler eksik")
    def test_oyun_afisi_sablon_pdf_ile_8_boyut_tam_puan(self):
        kok = Path(__file__).resolve().parent.parent
        sablon_metin = (kok / "assets" / "fransizca-oyun-afisi-sablon.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as d:
            md_yol = Path(d) / "MISSION-POURQUOI-OYUN-AFISI.md"
            pdf_yol = Path(d) / "MISSION-POURQUOI-OYUN-AFISI.pdf"
            md_yol.write_text(sablon_metin, encoding="utf-8")
            pdf_yol.write_bytes(pdf_uret.pdf([pdf_uret.satirlar(10, 14)]))
            tampon = io.StringIO()
            with contextlib.redirect_stdout(tampon):
                rc = fh.main([str(md_yol), "--pdf", str(pdf_yol), "--json"])
            self.assertEqual(rc, 0, tampon.getvalue())
            veri = json.loads(tampon.getvalue())
            self.assertEqual(veri["hazirlik"]["kip"], "oyun-afisi")
            self.assertEqual(veri["hazirlik"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["bulgular"], [])
            self.assertEqual(veri["sinac"]["karar"], "tanımlı kapsamda uygun")
            if shutil.which("pdftotext") and shutil.which("pdffonts"):
                self.assertEqual(veri["sinac"]["olculen_boyut"], 8)
                self.assertEqual(veri["sinac"]["toplam"], 16)
                self.assertEqual(veri["sinac"]["azami"], 16)

    def test_oyun_afisi_yilan_satir_ters_ve_kare_sirasi(self):
        bozuk_tahta = """---
baslik: "Mission Oyun Afişi"
tur: "pano"
yon: yatay
---
<div class="tahta-cerceve">
<div class="yilan-satir">
<div class="kare"><div class="no"><span>1</span></div></div>
<div class="kare"><div class="no"><span>2</span></div></div>
</div>
<div class="yilan-satir">
<div class="kare"><div class="no"><span>3</span></div></div>
<div class="kare"><div class="no"><span>5</span></div></div>
</div>
</div>
"""
        s_bozuk = fh.hazirlik_denetle(bozuk_tahta, "MISSION-OYUN-AFISI.md")
        self.assertEqual(s_bozuk["kip"], "oyun-afisi")
        kurallar = [b["kural"] for b in s_bozuk["bulgular"]]
        self.assertIn("fr_oyun_bolge_eksik", kurallar)
        self.assertEqual(kurallar.count("fr_oyun_yilan_sira"), 2)

        temiz_tahta = """---
baslik: "Mission Oyun Afişi"
tur: "pano"
yon: yatay
---
<div class="kemer"><h1>MISSION</h1></div>
<div class="tahta-cerceve">
<div class="yilan-satir">
<div class="kare"><div class="no"><span>1</span></div></div>
<div class="kare"><div class="no"><span>2</span></div></div>
</div>
<div class="yilan-satir ters">
<div class="kare"><div class="no"><span>3</span></div></div>
<div class="kare"><div class="no"><span>4</span></div></div>
</div>
</div>
<table class="kw"><tr><td>le train</td><td>/lö tren/</td><td>tren</td></tr></table>
<table class="dlg"><tr><td>👩‍🏫 Hoca</td><td>Pourquoi ? /purkua/ Neden?</td></tr></table>
"""
        s_temiz = fh.hazirlik_denetle(temiz_tahta, "MISSION-OYUN-AFISI.md")
        self.assertEqual(s_temiz["kip"], "oyun-afisi")
        self.assertEqual(s_temiz["bulgular"], [])

    def test_aksansiz_fransizca_noktali_i_yakalanir_turkce_sapkali_korunur(self):
        metin = (
            TEMIZ_PANO
            + "\n# LES ADJECTİFS POSSESSİFS ET LE DİALOGUE QUOTİDİEN\n"
            + "## LA PRONONCİATİON ET LES ARTİCLES PARTİTİFS — HÂLİ, HİKÂYESİ, İSTİKLÂL, KÜTÜPHANESİ, ŞİMDİKİ\n"
        )
        s = fh.hazirlik_denetle(metin, "PANO.md", "pano")
        yakalanan = {b["ornek"] for b in s["bulgular"] if b["kural"] == "fr_buyuk_i_noktali"}
        self.assertEqual(
            yakalanan,
            {"ADJECTİFS", "POSSESSİFS", "DİALOGUE", "QUOTİDİEN", "PRONONCİATİON", "ARTİCLES", "PARTİTİFS"},
        )

    def test_cok_satirli_css_kelime_kirma_yakalanir(self):
        metin = TEMIZ_PANO.replace(
            "overflow-wrap: normal;",
            "overflow-wrap :\n    anywhere !important;\n  word-break:\n    break-all;",
        )
        s = fh.hazirlik_denetle(metin, "PANO.md", "pano")
        css_bulgu = [b for b in s["bulgular"] if b["kural"] == "fr_css_kelime_kirma"]
        self.assertEqual(len(css_bulgu), 2)

    def test_em_etiketi_icinde_yildiz_yakalanir(self):
        metin = TEMIZ_PANO + '\n<p><em class="ornek">Il fait froid, **alors** je reste.</em></p>\n'
        s = fh.hazirlik_denetle(metin, "PANO.md", "pano")
        self.assertIn("fr_italik_icinde_yildiz", {b["kural"] for b in s["bulgular"]})

    def test_bagimsiz_kor_karsi_ornek_kumesi_24_belge(self):
        veri_yol = Path(BURA) / "tests" / "fransizca_karsi_ornekler.json"
        self.assertTrue(veri_yol.is_file())
        kayitlar = json.loads(veri_yol.read_text(encoding="utf-8"))
        self.assertEqual(len(kayitlar), 24)
        for k in kayitlar:
            with self.subTest(id=k["id"], dosya=k["dosya_adi"]):
                sonuc = fh.hazirlik_denetle(k["md"], k["dosya_adi"], k["kip"])
                bulgular = [b["kural"] for b in sonuc["bulgular"]]
                if k["beklenen_durum"] == "kusurlu":
                    self.assertTrue(bulgular, f"{k['id']} kaçtı: {k['aciklama']}")
                else:
                    self.assertEqual(bulgular, [], f"{k['id']} yanlış alarm verdi: {sonuc['bulgular']}")


if __name__ == "__main__":
    unittest.main()
