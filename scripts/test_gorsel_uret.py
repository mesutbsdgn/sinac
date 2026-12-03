#!/usr/bin/env python3
"""gorsel_uret.py birim testleri (ağ yok, gerçek sağlayıcı çağrılmaz): python3 scripts/test_gorsel_uret.py"""
from __future__ import annotations

import base64
import contextlib
import importlib.util
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
BURA = Path(__file__).resolve().parent
sys.path.insert(0, str(BURA))
import gorsel_uret as gu  # noqa: E402

LISTE_YOLU = BURA.parent / "assets" / "hikaye-gorsel" / "istemler.json"
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC")
KUCUK = {"karakter": "a fox", "stil": "gouache", "oran": "4:3",
         "sahneler": [{"ad": "s01", "sahne": "waves."}, {"ad": "zemin", "sahne": "a village", "karaktersiz": True}]}


def sahte_calistir(cagrilar, bozuk=()):
    def calistir(komut, **kw):
        cagrilar.append((komut, kw))
        metin = kw.get("input") or " ".join(komut)
        ad = "zemin" if ("as zemin.png" in metin or "--out-prefix zemin" in metin) else "s01"
        if ad in bozuk:
            return subprocess.CompletedProcess(komut, 1, "", "kota bitti")
        (Path(kw["cwd"]) / f"{ad}.png").write_bytes(PNG)
        return subprocess.CompletedProcess(komut, 0, "", "")
    return calistir


JPEG_VAR = bool(importlib.util.find_spec("PIL") or shutil.which("sips"))
jpeg_gerekir = unittest.skipUnless(JPEG_VAR, "JPEG dönüştürücü yok (Pillow ya da sips)")


class GorselUretTest(unittest.TestCase):
    def test_hazir_liste_sablondaki_gorsellerle_eslesir(self):
        liste = gu.liste_oku(LISTE_YOLU)
        adlar = {s["ad"] for s in liste["sahneler"]}
        self.assertEqual(len(adlar), 13)
        for ad in adlar:
            self.assertTrue((LISTE_YOLU.parent / f"{ad}.jpg").is_file(), ad)

    def test_istem_kahraman_ve_yazi_yasagi(self):
        istem = gu.istem_kur(KUCUK, KUCUK["sahneler"][0], referansli=True)
        for parca in ("a fox", "reference image", "Scene: waves", "no text"):
            self.assertIn(parca, istem)
        zemin = gu.istem_kur(KUCUK, KUCUK["sahneler"][1])
        self.assertNotIn("a fox", zemin)
        self.assertIn("no characters", zemin)

    def test_saglayici_tespiti(self):
        h = gu.hazir_saglayicilar(env={}, bul=lambda k: "/x" if k == "codex" else None)
        self.assertEqual(h, {"codex": True, "gemini": False, "bailian": False, "elle": True})
        self.assertTrue(gu.hazir_saglayicilar(env={"GEMINI_API_KEY": "x"}, bul=lambda k: None)["gemini"])

    def test_varsayilan_kip_hicbir_sey_uretmez(self):
        with tempfile.TemporaryDirectory() as d:
            hedef = Path(d) / "g"
            cikti = io.StringIO()
            with contextlib.redirect_stdout(cikti):
                self.assertEqual(gu.main([str(LISTE_YOLU), "-o", str(hedef)]), 0)
            self.assertFalse(hedef.exists())
            self.assertIn("Hiçbir şey üretilmedi", cikti.getvalue())

    @jpeg_gerekir
    def test_codex_ve_bailian_uretir_var_olani_atlar(self):
        for saglayici in ("codex", "bailian"):
            with self.subTest(saglayici), tempfile.TemporaryDirectory() as d:
                cagrilar = []
                s = gu.uret(KUCUK, Path(d), saglayici, calistir=sahte_calistir(cagrilar))
                self.assertEqual(sorted(s["uretilen"]), ["s01", "zemin"])
                self.assertTrue((Path(d) / "s01.jpg").is_file())
                s2 = gu.uret(KUCUK, Path(d), saglayici, calistir=sahte_calistir(cagrilar))
                self.assertEqual((s2["uretilen"], len(s2["atlanan"]), len(cagrilar)), ([], 2, 2))

    @jpeg_gerekir
    def test_codex_referansi_ekler_zemine_eklemez(self):
        with tempfile.TemporaryDirectory() as d:
            ref = Path(d) / "ref.png"
            ref.write_bytes(PNG)
            cagrilar = []
            gu.uret(KUCUK, Path(d) / "c", "codex", referans=ref, paralel=1, calistir=sahte_calistir(cagrilar))
            self.assertIn("-i", cagrilar[0][0])
            self.assertNotIn("-i", cagrilar[1][0])
            self.assertIn("workspace-write", cagrilar[0][0])

    @jpeg_gerekir
    def test_bir_sahnenin_hatasi_otekini_durdurmaz(self):
        with tempfile.TemporaryDirectory() as d:
            s = gu.uret(KUCUK, Path(d), "codex", calistir=sahte_calistir([], bozuk=("zemin",)))
            self.assertEqual(s["uretilen"], ["s01"])
            self.assertIn("kota bitti", s["hata"]["zemin"])

    @jpeg_gerekir
    def test_elle_istem_dosyasi_ve_sonra_ice_alma(self):
        with tempfile.TemporaryDirectory() as d:
            k = Path(d)
            s = gu.uret(KUCUK, k, "elle")
            self.assertEqual(sorted(s["bekleyen"]), ["s01", "zemin"])
            self.assertIn("s01.png", (k / "ISTEMLER.md").read_text(encoding="utf-8"))
            (k / "s01.png").write_bytes(PNG)
            s = gu.uret(KUCUK, k, "elle")
            self.assertEqual((s["uretilen"], s["bekleyen"]), (["s01"], ["zemin"]))

    def test_gemini_govdesi_ve_yanit_ayiklama(self):
        g = gu.gemini_govdesi("x", "4:3", None)
        self.assertEqual(g["response_format"], {"type": "image", "aspect_ratio": "4:3"})
        yanit = {"steps": [{"type": "thought"}, {"type": "model_output", "content": [
            {"type": "text", "text": "a"}, {"type": "image", "data": base64.b64encode(PNG).decode()}]}]}
        self.assertEqual(gu.gemini_gorseli(yanit), PNG)
        with self.assertRaises(RuntimeError):
            gu.gemini_gorseli({"steps": []})

    def test_gecersiz_ad_ve_bilinmeyen_sahne_reddedilir(self):
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d) / "l.json"
            yol.write_text('{"sahneler":[{"ad":"../x","sahne":"y"}]}', encoding="utf-8")
            with self.assertRaises(ValueError):
                gu.liste_oku(yol)
            with self.assertRaises(ValueError):
                gu.uret(KUCUK, Path(d), "elle", yalniz=["s99"])


if __name__ == "__main__":
    unittest.main()
