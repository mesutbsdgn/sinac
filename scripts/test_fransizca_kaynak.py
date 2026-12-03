#!/usr/bin/env python3
"""fransizca_kaynak.py birim testleri (uydurma küçük kitaplık, ağ yok): python3 scripts/test_fransizca_kaynak.py"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
BURA = Path(__file__).resolve().parent
sys.path.insert(0, str(BURA))
import fransizca_kaynak as fk  # noqa: E402


def kitaplik(kok: Path) -> None:
    dosyalar = {
        "KITAPLIK/03_GRAMER/Gramer-A/kisim-01.md":
            "<!-- sayfa 4 -->\n# Olumsuzluk\nne … pas fiili sarar: Je n’aime pas le thé.\n<!-- sayfa 5 -->\nAutre page.\n",
        "KITAPLIK/01_DERS-KITAPLARI/A1/Ders-B/kisim-01.md":
            "<!-- sayfa 12 -->\n— Comment tu t'appelles ?\n— Je m'appelle Anna.\nJe n'aime pas le thé !\n",
        "KITAPLIK/02_ALISTIRMA/Alistirma-C.md": "<!-- sayfa 2 -->\nComment on dit « livre » en français ?\n",
        "KITAPLIK/03_GRAMER/Ek-Gramer-Notlari/not.md": "Bonne soirée à tous.\n",
        "KITAPLIK/01_DERS-KITAPLARI/A1/Ders-B/00-INDEKS.md": "Indeks cümlesi seulement ici.\n",
        "KITAPLIK/08_SHOPIER-12-KITAP/butik.md": "Phrase de la boutique seulement.\n",
        "_SISTEM/hoca-kaliplari.md": "Ça roule, ma poule ?\n",
    }
    for ad, icerik in dosyalar.items():
        yol = kok / ad
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_text(icerik, encoding="utf-8")


class KaynakTest(unittest.TestCase):
    def setUp(self):
        self.gecici = tempfile.TemporaryDirectory()
        self.addCleanup(self.gecici.cleanup)
        self.kok = Path(self.gecici.name)
        kitaplik(self.kok)
        self.parcalar = fk.kitaplik_oku(self.kok, self.kok / fk.HOCA_VARSAYILAN)

    def test_kalip_tirnak_ve_noktalama_farkini_yok_sayar_katman_sirasi(self):
        s = fk.kalip_ara(self.parcalar, "Je n'aime pas le thé")
        self.assertEqual(s["kitap_sayisi"], 2)
        self.assertTrue(s["yerler"][0].startswith("[kural] Gramer-A · s. 4"))
        self.assertTrue(s["yerler"][1].startswith("[ders] Ders-B · s. 12"))

    def test_aksan_ve_sozcuk_siniri_korunur(self):
        self.assertEqual(fk.kalip_ara(self.parcalar, "Je n'aime pas le the")["sayi"], 0)
        self.assertEqual(fk.kalip_ara(self.parcalar, "aime pas le th")["sayi"], 0)

    def test_uc_noktali_kalip_yakinlik_ve_sira_ister(self):
        self.assertEqual(fk.kalip_ara(self.parcalar, "Comment on dit… en français")["sayi"], 1)
        self.assertEqual(fk.kalip_ara(self.parcalar, "Autre page … le thé")["sayi"], 0)
        self.assertEqual(fk.kalip_ara(self.parcalar, "en français … Comment on dit")["sayi"], 0)
        self.assertEqual(fk.kalip_ara(self.parcalar, "ne … thé")["sayi"], 0)  # arada 4'ten çok sözcük

    def test_disarida_birakilanlar_ve_hoca_onceligi(self):
        for ifade in ("seulement ici", "de la boutique"):
            self.assertEqual(fk.kalip_ara(self.parcalar, ifade)["sayi"], 0)
        self.assertTrue(fk.kalip_ara(self.parcalar, "Ça roule, ma poule")["yerler"][0].startswith("[hoca]"))
        self.assertTrue(fk.kalip_ara(self.parcalar, "Bonne soirée")["yerler"][0].startswith("[ornek]"))

    def test_konu_aramasi_aksansiz_ve_sayfali(self):
        s = fk.konu_ara(self.parcalar, "olumsuzluk aime")
        self.assertIn("Gramer-A · s. 4", s[0]["yer"])

    def test_belge_cumleleri_turkce_katmani_ve_okunusu_atar(self):
        belge = ('---\nbaslik: "Deneme belgesi"\n---\n<style>p { color: red; }</style>\n<!-- gizli not burada -->\n'
                 '<p><b>Je m’appelle Anna.</b> <span class="tr">Benim adım Anna.</span> /jö mapel ana/</p>\n'
                 '<span>Dis ton<br>prénom.</span>\n')
        self.assertEqual(fk.belge_cumleleri(belge), ["Je m’appelle Anna.", "Dis ton prénom."])

    def test_dokum_cikis_kodu_ve_rapor(self):
        belge = self.kok / "b.md"
        belge.write_text("Je m'appelle Anna.\nDis ton prénom.\n", encoding="utf-8")
        rapor = self.kok / "b.kaynak.md"
        with contextlib.redirect_stdout(io.StringIO()):
            kod = fk.main(["--proje-kok", str(self.kok), "--belge", str(belge), "--rapor", str(rapor)])
        self.assertEqual(kod, 3)
        metin = rapor.read_text(encoding="utf-8")
        self.assertIn("- [ ] Dis ton prénom.", metin)
        self.assertIn("Ders-B · s. 12", metin)

    def test_kok_secim_sirasi_ve_eksik_kok(self):
        self.assertEqual(fk.kok_bul(None, env={"SINAC_FRANSIZCA_KOK": str(self.kok)}, ayar={}), self.kok)
        self.assertEqual(fk.kok_bul(None, env={}, ayar={"kok": str(self.kok)}), self.kok)
        self.assertIsNone(fk.kok_bul(None, env={}, ayar={}))


if __name__ == "__main__":
    unittest.main()
