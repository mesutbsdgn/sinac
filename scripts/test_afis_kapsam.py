"""python3 scripts/test_afis_kapsam.py"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
import afis_kapsam as ak


class Kapsam(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.md = Path(self.t.name) / "afis.md"
        self.pdf = self.md.with_suffix(".pdf")
        self.profil = self.md.with_suffix(".kapsam.json")
        self.veri = {"kurallar": [{"ad": "Rol", "sec": "footer > .rol", "adet": 2,
                                  "icerik": [["l'agence"], ["balcon"]], "resim": 1}]}
        self.metin = """<footer>
<article class="rol"><svg role="img" aria-label="ev"></svg>L’agence</article>
<article class="rol"><img src="x" alt="ev">Balcon</article></footer>"""
        self.md.write_text(self.metin)
        self.profil.write_text(json.dumps(self.veri))

    def test_tam(self):
        self.assertEqual(ak.karsilastir(self.metin, self.veri), [])

    def test_satir(self):
        for gizli in ('<!--Balcon-->', '<style>Balcon</style>', '<script>Balcon</script>',
                      '<b hidden>Balcon</b>', '<i style="display: none">Balcon</i>'):
            b = ak.karsilastir(self.metin.replace("Balcon", gizli), self.veri)
            self.assertEqual((b[0]["satir"], b[0]["kural"]), (3, "fr_kapsam_ifade"))

    def test_sira(self):
        b = ak.karsilastir(self.metin.replace("L’agence", "Balcon").replace(">Balcon</article></footer>", ">L’agence</article></footer>"), self.veri)
        self.assertEqual(len(b), 2)

    def test_sayi_siniri(self):
        self.assertFalse(ak.icerir("130 m²", "30 m²"))
        self.assertFalse(ak.icerir("12 min", "2 min"))
        self.assertFalse(ak.icerir("500", "50"))
        self.assertTrue(ak.icerir("1 100 €", "1 100 €"))

    def test_resim(self):
        self.assertEqual(ak.karsilastir(self.metin.replace('alt="ev"', ''), self.veri)[0]["kural"], "fr_kapsam_gorsel")

    def test_adet(self):
        self.assertEqual(ak.karsilastir(self.metin.replace('class="rol"', ''), self.veri)[0]["kural"], "fr_kapsam_adet")

    def test_inceleme(self):
        def olc():
            return ak.denetle(self.md, self.pdf, self.profil, self.metin)
        self.assertEqual(len(olc()["elle_bekleyen"]), 5)
        self.pdf.write_bytes(b"v1")
        kayit = {k: {"uygun": True, "kanit": "incelenen panel"} for k in ak.ELLE}
        kayit["kimlik"] = olc()["kimlik"]
        self.md.with_suffix(".inceleme.json").write_text(json.dumps(kayit))
        self.assertFalse(olc()["elle_bekleyen"])
        self.pdf.write_bytes(b"v2")
        self.assertEqual(len(olc()["elle_bekleyen"]), 5)

    def calistir(self):
        return subprocess.run([sys.executable, str(Path(__file__).with_name("fransizca_hazirlik.py")),
                               str(self.md), "--json"], capture_output=True, text=True)

    def test_bozuk(self):
        for profil in ("{}", "null", "[]", '{"kurallar": []}', "{"):
            self.profil.write_text(profil)
            self.assertEqual(self.calistir().returncode, 2)

    def test_zorunlu_profil(self):
        self.md.write_text("---\nkapsam: zorunlu\n---\n" + self.metin)
        self.profil.unlink()
        self.assertEqual(self.calistir().returncode, 2)

    def test_inceleme_olmadan(self):
        self.md.write_text("---\ntur: pano\nyon: yatay\nhedef: Konutları karşılaştır\ndenetim: 2026-12-22 Test\n---\n" + self.metin)
        sonuc = self.calistir()
        self.assertEqual(sonuc.returncode, 3, sonuc.stdout)
        self.assertEqual(json.loads(sonuc.stdout)["karar"], "karar için denetim eksik")

    def test_birlesik(self):
        self.md.write_text(self.metin.replace("Balcon", "Garage"))
        sonuc = self.calistir()
        self.assertEqual(sonuc.returncode, 1)
        self.assertEqual(json.loads(sonuc.stdout)["karar"], "yayına engel var")


if __name__ == "__main__":
    unittest.main()
