"""Sohbet, Agent Skills, Claude Code ve yerel MCP dağıtım denetimleri."""
import asyncio
import codecs
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True
DIZIN = Path(__file__).resolve().parent
sys.path.insert(0, str(DIZIN))
import paketle
from sinac_mcp import sinac_denetle


class Paket(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gecici = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.gecici.cleanup)
        cls.kok = Path(cls.gecici.name)
        paketle.paketle(cls.kok)
        with zipfile.ZipFile(cls.kok / "SINAC-CHATGPT.zip") as z:
            z.extractall(cls.kok)
        cls.beceri = cls.kok / "sinac"

    def test_rehber(self):
        kaynak = (self.beceri / "SINAC-CHATGPT.md").read_bytes()
        txt = (self.kok / "SINAC-CHATGPT.txt").read_bytes()
        self.assertTrue(txt.startswith(codecs.BOM_UTF8))
        self.assertEqual(txt.decode("utf-8-sig"), kaynak.decode("utf-8"))
        self.assertIn("Sınaç", txt.decode("utf-8-sig"))
        self.assertFalse(kaynak.startswith(codecs.BOM_UTF8))
        self.assertEqual((self.kok / "SINAC-CHATGPT.md").read_bytes(), kaynak)

    def test_baslatma_mesaji(self):
        mesaj = (self.kok / "BASLAT.txt").read_text(encoding="utf-8-sig").strip()
        self.assertIn("https://raw.githubusercontent.com/mesutbsdgn/sinac/main/SINAC-CHATGPT.md", mesaj)
        for dosya in ("README.md", "docs/uyumluluk.md", "BASLAT.txt"):
            self.assertIn(mesaj, (paketle.KOK / dosya).read_text(encoding="utf-8-sig"))

    def test_kesik_rehber(self):
        s = (self.beceri / "SINAC-CHATGPT.md").read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            paketle.rehberi_dogrula(s.rsplit("Rehber sonu", 1)[0], s.split()[2])

    def test_eksik_komut_ve_boyut(self):
        s = (self.beceri / "SINAC-CHATGPT.md").read_text(encoding="utf-8")
        for kusur in (s.replace("/kiyasla", "/rapor"), s.replace("4. **", "")):
            with self.assertRaises(ValueError):
                paketle.rehberi_dogrula(kusur, s.split()[2])

    def test_eski_surum(self):
        s = (self.beceri / "SINAC-CHATGPT.md").read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            paketle.rehberi_dogrula(s, "0.0.0")

    def test_beceri(self):
        with zipfile.ZipFile(self.kok / "SINAC-CHATGPT.zip") as z:
            self.assertIn("sinac/SKILL.md", z.namelist())
            self.assertIn("sinac/scripts/video_denetim.py", z.namelist())
            self.assertIn("sinac/scripts/gorsel_ihtiyac.py", z.namelist())
            self.assertIn("sinac/references/video.md", z.namelist())
            for ad in z.namelist():
                self.assertTrue(ad.startswith("sinac/"))
                self.assertNotIn("..", Path(ad).parts)
                self.assertNotIn("yerel-kaynak.json", ad)
                self.assertNotIn(".git", ad)

    def test_eklenti(self):
        with zipfile.ZipFile(self.kok / "SINAC-CLAUDE-CODE.zip") as z:
            m = json.loads(z.read(".claude-plugin/plugin.json"))
            self.assertEqual(m["name"], "sinac")
            self.assertEqual(z.read("skills/sinac/SKILL.md"), (self.beceri / "SKILL.md").read_bytes())
            self.assertIn(m["version"], (self.beceri / "SINAC-CHATGPT.md").read_text(encoding="utf-8"))

    def test_paket_calistir(self):
        p = subprocess.run([sys.executable, "-B", "-S", "-X", "utf8", "scripts/kurulum_doktoru.py", "--json"],
                           cwd=self.beceri, capture_output=True, encoding="utf-8", timeout=60)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertTrue(json.loads(p.stdout)["temel_hazir"])

    def test_paket_ayni(self):
        paketle.paketle(self.kok / "ikinci")
        for ad in ("SINAC-CHATGPT.zip", "SINAC-CLAUDE-CODE.zip"):
            self.assertEqual((self.kok / ad).read_bytes(), (self.kok / "ikinci" / ad).read_bytes())


class Arac(unittest.TestCase):
    def test_bos(self):
        with self.assertRaises(ValueError):
            sinac_denetle("  ")

    def test_yer_tutucu(self):
        rapor = sinac_denetle("# Ders\nTODO")
        self.assertEqual(rapor["karar"], "yayına engel var")
        self.assertFalse(rapor["pdf_icerik_denetlendi"])

    @unittest.skipUnless(importlib.util.find_spec("mcp"), "İsteğe bağlı MCP SDK yok")
    def test_stdio(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        async def dene():
            p = StdioServerParameters(command=sys.executable, args=["-B", str(DIZIN / "sinac_mcp.py")])
            async with stdio_client(p) as (r, w):
                async with ClientSession(r, w) as oturum:
                    await oturum.initialize()
                    self.assertEqual([t.name for t in (await oturum.list_tools()).tools], ["sinac_denetle"])
                    metin = (DIZIN.parent / "ornekler/ilk-not.md").read_text(encoding="utf-8")
                    for belge in (metin, metin.replace("TODO", "30 cm².")):
                        yanit = await oturum.call_tool("sinac_denetle", {"metin": belge})
                        self.assertFalse(yanit.isError)
                        self.assertEqual(yanit.structuredContent["karar"], sinac_denetle(belge)["karar"])
                    self.assertTrue((await oturum.call_tool("sinac_denetle", {"metin": ""})).isError)

        asyncio.run(asyncio.wait_for(dene(), timeout=60))


if __name__ == "__main__":
    unittest.main()
