import unittest

from video_denetim import decide, plan


def step(k, t="Açıklama", pause=0):
    return {"goster": [k], "soyle": t, "dusun": pause}


def scene(t, *a, **kw):
    return dict(tur=t, baslik_seridi=t, kaynak="Kaynak", adimlar=list(a), **kw)


class TestVideo(unittest.TestCase):
    def setUp(self):
        qs = [{"soru": "Neden?", "cevap": "Örnek"} for _ in range(3)]
        self.d = {
            "ders": {"hedef": "Öğrenme"},
            "sahneler": [
                scene("kapak", step("baslik")),
                scene("akis", step("k1", "Örnek"), step("k2"), kutular=["a", "b"]),
                scene(
                    "soru",
                    *[
                        a
                        for i in range(1, 4)
                        for a in (step("s" + str(i), "Neden?", 4), step("c" + str(i)))
                    ],
                    sorular=qs,
                ),
                scene("ozet", step("s1"), satirlar=["a", "b"]),
            ],
        }

    def test_basari(self):
        self.assertEqual(decide(plan(self.d)), 0)

    def test_sure(self):
        self.d["sahneler"][2]["adimlar"][0]["dusun"] = 0
        self.assertEqual(decide(plan(self.d)), 1)

    def test_sekil(self):
        self.d["sahneler"][1]["tur"] = "tablo"
        self.assertEqual(decide(plan(self.d)), 1)

    def test_kaynak(self):
        self.d["sahneler"][1]["kaynak"] = ""
        self.assertEqual(decide(plan(self.d)), 1)

    def test_esik(self):
        self.assertEqual(decide({"puan": 84.9, "esik": 85, "bulgular": []}), 1)

    def test_mekansal(self):
        for text in (
            "Mevzilenme esasları",
            "İLERİDEN GERİYE kademelenme",
            "Mevzi seçimi",
            "Sağ ve sol kanatlar",
        ):
            self.d["sahneler"][1]["baslik_seridi"] = text
            r = plan(self.d)
            self.assertEqual(decide(r), 1)
            self.assertTrue(
                any(b["kural"] == "V10" and b["sahne"] == 2 for b in r["bulgular"])
            )

    def test_mevzi_suresi(self):
        self.d["sahneler"][1]["baslik_seridi"] = "Mevzi değiştirme süresi"
        self.assertEqual(plan(self.d)["gorsel_ihtiyac"], [])

    def test_kademe(self):
        s = self.d["sahneler"][1]
        s.update(
            tur="kademeler",
            baslik_seridi="İleriden geriye",
            yon_etiket="Geri",
            kademeler=[{}, {}],
        )
        self.assertEqual(decide(plan(self.d)), 0)
        s["adimlar"].reverse()
        self.assertEqual(decide(plan(self.d)), 1)

    def test_bos_dosya(self):
        s = self.d["sahneler"][1]
        s.update(
            tur="gorsel_kalem", baslik_seridi="Mevzilenme esasları", dosya="olmayan.png"
        )
        self.assertEqual(decide(plan(self.d)), 1)


if __name__ == "__main__":
    unittest.main()
