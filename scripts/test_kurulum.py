"""Temiz ortamda çalıştırılabilir kurulum ve hata iletisi testleri."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
DIZIN = Path(__file__).resolve().parent
sys.path.insert(0, str(DIZIN))
import kurulum_doktoru as doktor


class Kurulum(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.kok = Path(temp.name)
        self.notum = self.kok / "öğrenci notu.md"
        self.notum.write_text("Je cherche une maison.\n", encoding="utf-8")

    def komut(self, betik, *arg):
        ortam = dict(os.environ, PATH="", PYTHONUTF8="1")
        ortam.pop("SINAC_FRANSIZCA_KOK", None)
        return subprocess.run([sys.executable, "-B", "-S", "-X", "utf8", str(DIZIN / betik), *arg],
                              cwd=self.kok, env=ortam, capture_output=True, encoding="utf-8", timeout=60)

    def test_temel(self):
        p = self.komut("kurulum_doktoru.py", "--json")
        self.assertEqual(p.returncode, 0, p.stderr + p.stdout)
        r = json.loads(p.stdout)
        self.assertTrue(r["temel_hazir"])
        self.assertTrue(any(s["ad"] == "pdftotext" and not s["var"] for s in r["kontroller"]))

    def test_bozuk_kurulum(self):
        self.assertFalse(doktor.incele(self.kok)["temel_hazir"])

    def test_yanlis_ornek(self):
        (self.kok / "ornekler").mkdir()
        (self.kok / "scripts").mkdir()
        shutil.copy(DIZIN / "ogretim_denetim.py", self.kok / "scripts")
        shutil.copytree(DIZIN.parent / "references", self.kok / "references")
        shutil.copy(self.notum, self.kok / "ornekler/ilk-not.md")
        self.assertFalse(doktor.ornek_dene(self.kok))

    def test_kitapliksiz(self):
        rapor = self.kok / "rapor.md"
        p = self.komut("fransizca_kaynak.py", "--belge", self.notum, "--kitapliksiz", "--rapor", rapor)
        self.assertEqual(p.returncode, 3, p.stderr)
        metin = rapor.read_text(encoding="utf-8")
        self.assertIn("karşılaştırması yapılmadı", metin)
        self.assertIn("maison", metin)
        self.assertNotIn("bulunamadı", metin)

    def test_kok_yok(self):
        shutil.copy(DIZIN / "fransizca_kaynak.py", self.kok)
        p = self.komut(self.kok / "fransizca_kaynak.py", "--konu", "maison")
        self.assertEqual(p.returncode, 3)
        self.assertIn("Kitaplıksız", p.stdout)

    def test_gecersiz_kok(self):
        p = self.komut("fransizca_kaynak.py", "--konu", "maison", "--proje-kok", "yok")
        self.assertEqual(p.returncode, 2)

    def test_girdiyi_ezme(self):
        p = self.komut("fransizca_kaynak.py", "--kitapliksiz", "--belge", self.notum, "--rapor", self.notum)
        self.assertEqual(p.returncode, 2)
        self.assertTrue(self.notum.read_text(encoding="utf-8").startswith("Je cherche"))

    def test_eksik_markdown(self):
        p = self.komut("fransizca_afis_uret.py", self.notum, "--cikti", "test.pdf")
        self.assertEqual(p.returncode, 2)
        self.assertIn("pip install Markdown", p.stderr)
        self.assertNotIn("Traceback", p.stderr)

    def test_eksik_poppler(self):
        self.notum.with_suffix(".pdf").write_bytes(b"%PDF-1.4")
        p = self.komut("ogretim_denetim.py", self.notum, "--json")
        self.assertEqual(p.returncode, 3, p.stderr)
        self.assertIn("Poppler", p.stdout)

    def test_duzeltilmis_ornek(self):
        s = (DIZIN.parent / "ornekler/ilk-not.md").read_text(encoding="utf-8")
        self.notum.write_text(s.replace("TODO", "5 × 6 = 30 cm²."), encoding="utf-8")
        p = self.komut("ogretim_denetim.py", self.notum, "--json")
        self.assertEqual(p.returncode, 3, p.stderr)
        self.assertNotIn("yer_tutucu", p.stdout)


if __name__ == "__main__":
    unittest.main()
