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


if __name__ == "__main__":
    unittest.main()
