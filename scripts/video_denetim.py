"""Sınaç video profili. Yerel KARSU ders YAML, MP4, zaman ve SRT denetimi."""

import argparse
import hashlib
import json
import math
import re
import subprocess as sp
import sys
from pathlib import Path

from ogretim_denetim import denetle
from gorsel_ihtiyac import incele


def norm(t):
    return "".join(t.split())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plan(d, root=Path(".")):
    needs = []
    scenes = d["sahneler"]
    if not scenes:
        raise ValueError("Sahne yok")
    issues = []
    parts = []
    body = []
    visual = []
    examples = []
    questions = 0
    questions_ok = 0
    md = []
    lines = {}

    def add(i, k, why, hard=True):
        issues.append({"sahne": i, "kural": k, "eylem": why, "zorunlu": hard})

    for i, s in enumerate(scenes, 1):
        kind = s["tur"]
        steps = s["adimlar"]
        if not steps:
            raise ValueError(f"{i}. sahne boş")
        tags = {g: j for j, a in enumerate(steps) for g in a.get("goster", [])}
        text = " ".join(a["soyle"] for a in steps)
        if not s.get("kaynak", "").strip():
            add(i, "V01", "Kaynak konumunu doğrula ve yaz.")
        if not all(a["soyle"].strip() and a.get("goster") for a in steps):
            add(i, "V02", "Her anlatım adımını bir gösterimle eşleştir.")
        md.append("## " + s["baslik_seridi"])
        for a in steps:
            md.append(" ".join(a["soyle"].splitlines()))
            lines[len(md)] = i
        if kind == "soru":
            for j, q in enumerate(s["sorular"], 1):
                questions += 1
                a = tags.get(f"s{j}", -1)
                b = tags.get(f"c{j}", -1)
                if not (
                    0 <= a < b
                    and steps[a].get("dusun", 0) >= 3
                    and q["soru"].strip()
                    and q["cevap"].strip()
                ):
                    add(
                        i,
                        "V03",
                        f"{j}. yerel soruda önce soru, en az 3 sn süre ve ayrı cevap sağla.",
                    )
                else:
                    questions_ok += 1
        elif kind not in ("kapak", "ozet"):
            body.append(i)
            checks = incele(s, i, root) if kind != "hizli_tekrar" else []
            needs.extend(checks)
            for check in checks:
                if check["durum"] == "eksik":
                    add(i, "V10", check["eylem"])
            shape = (
                kind == "akis"
                and len(s.get("kutular", [])) >= 2
                or kind == "kademeler"
                and len(s.get("kademeler", [])) >= 2
                or kind
                in (
                    "namlu",
                    "acilar",
                    "yorunge",
                    "araliklar",
                    "silah",
                    "kavram_haritasi",
                    "zaman_seridi",
                    "grafik",
                    "gorsel_kalem",
                    "karsilastirma",
                )
            )
            linked = (
                len(
                    [
                        a
                        for a in steps
                        if set(a.get("goster", []))
                        - {"ust", "vurgu", "cerceve", "eksen"}
                    ]
                )
                >= 2
            )
            if shape and linked and all(x["durum"] != "eksik" for x in checks):
                visual.append(i)
            if re.search(
                r"örne[kğ]|söz gelimi|diyelim|arasındaki fark|karşılaşt|çünkü|bu nedenle|ilki |neden",
                text + " " + s["baslik_seridi"],
                re.IGNORECASE,
            ):
                examples.append(i)
            if len(text) > 80 and len(steps) < 2:
                add(i, "V04", "Anlatımı aşamalı gösterime böl.")
        parts.append({"no": i, "tur": kind, "adim": len(steps), "sekil": i in visual})
    if not body:
        raise ValueError("Öğretim sahnesi bulunamadı")
    target = bool(
        d["ders"].get("hedef")
        or re.search(
            "öğren|tanıyacak|kavrayacak|ayırt ede|hesaplayaca|çözecek",
            " ".join(x["soyle"] for x in scenes[0]["adimlar"]),
            re.IGNORECASE,
        )
    )
    recap = scenes[-1]["tur"] == "ozet" and len(scenes[-1].get("satirlar", [])) >= 2
    if not target:
        add(1, "V05", "Açılışta öğrencinin kazanımını belirt.")
    if not recap:
        add(len(scenes), "V06", "En az iki kavramı geri çağıran özet ekle.")
    if questions < 3:
        add(0, "V07", "En az üç ayrı soru ve cevap oluştur.")
    need = math.ceil(len(body) / 2)
    if len(visual) < need:
        for i in sorted(
            set(body) - set(visual), key=lambda n: scenes[n - 1]["tur"] == "tablo"
        )[: need - len(visual)]:
            add(
                i,
                "V08",
                "İlişkiyi açıklayan bir şekli en az iki anlatım adımında kalemle göster. Eşdeğer başka sahne seçilebilir.",
            )
    if not examples:
        add(
            body[0],
            "V09",
            "Kaynaklı örnek, neden veya karşılaştırma ekle, varsa elle doğrula.",
            False,
        )
    core = denetle("\n".join(md))
    if (
        d["ders"].get("kimlik", "").startswith(("kkt-", "top-obus"))
        and core["alan"] != "genel"
    ):
        auto = core["alan"]
        core = denetle("\n".join(md), alan="genel")
        core["ilk_tespit"] = auto
    for b in core["bulgular"]:
        if b["duzey"] in ("HATA", "ENGEL"):
            add(lines.get(b.get("satir"), 0), b["kural"], b["oneri"])
    score = {
        "hedef": 10 * int(target),
        "ozet": 10 * int(recap),
        "kaynak": 10 * sum(bool(s.get("kaynak")) for s in scenes) / len(scenes),
        "sinama": 25 * questions_ok / max(3, questions),
        "sekil": 25 * min(1, len(visual) / need),
        "ornek_belirtisi": 10 * int(bool(examples)),
        "adim": 10 * sum(len(scenes[n - 1]["adimlar"]) >= 2 for n in body) / len(body),
    }
    return {
        "elle": [
            "Örnek gerçekten kavramı açıklıyor mu?",
            "İşaretleme doğru nesne ve anlatımla eşzamanlı mı?",
            "Terimler ve cevaplar kaynakla, okunuşlar sesle uyumlu mu?",
        ],
        "puan": round(sum(score.values()), 1),
        "boyutlar": score,
        "bulgular": issues,
        "sahneler": parts,
        "sekil": visual,
        "gorsel_ihtiyac": needs,
        "ogretim": body,
        "ornek_belirtisi": examples,
        "soru": questions,
        "metin": core,
        "esik": 85,
    }


def cmd(*args):
    return sp.run(args, capture_output=True, check=True, timeout=240)


def sec(t):
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def film(d, r, video, zaman, srt):
    from PIL import Image, ImageChops, ImageStat

    def bad(i, k, why):
        r["bulgular"].append({"sahne": i, "kural": k, "eylem": why, "zorunlu": True})

    z = json.loads(zaman.read_text(encoding="utf-8"))
    if len(z) != len(d["sahneler"]):
        raise ValueError("Sahne sayısı farklı")
    probe = json.loads(
        cmd(
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-show_chapters",
            "-of",
            "json",
            video,
        ).stdout
    )
    v, a = [
        next(x for x in probe["streams"] if x["codec_type"] == ty)
        for ty in ("video", "audio")
    ]
    duration = float(v["duration"])
    if (
        abs(duration - float(a["duration"])) > 1 / 30
        or (v["width"], v["height"]) != (1920, 1080)
        or v["r_frame_rate"] != "30/1"
    ):
        bad(0, "M01", "Full HD, 30 FPS ve ses süresini düzelt.")
    if len(probe["chapters"]) != len(z):
        bad(0, "M02", "Bölüm işaretlerini yenile.")
    log = cmd(
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-xerror",
        "-i",
        video,
        "-af",
        "ebur128=peak=true:framelog=verbose",
        "-f",
        "null",
        "-",
    ).stderr.decode(errors="replace")
    loud = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", log)[-1])
    if not math.isfinite(loud) or not math.isfinite(peak):
        raise ValueError("Ses düzeyi ölçülemedi")
    if not -19 <= loud <= -15 or peak > -1:
        bad(0, "M03", "Ses seviyesini düzelt.")
    blocks = [
        b.splitlines()
        for b in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8-sig").strip())
    ]
    cues = [(*map(sec, b[1].split(" --> ")), "\n".join(b[2:])) for b in blocks]
    exp = []
    prev = 0
    for i, (s, sc) in enumerate(zip(d["sahneler"], z), 1):
        start = sc["baslangic"]
        end = start + sc["frames"] / 30
        if (
            sc["no"] != i
            or abs(start - prev) > 0.034
            or len(s["adimlar"]) != len(sc["adimlar"])
        ):
            bad(i, "M04", "Çizelgeyi dersle eşleştir.")
        prev = end
        if norm("".join(t for _, _, t in sc["altyazi"])) != norm(
            "".join(x["soyle"] for x in s["adimlar"])
        ):
            bad(i, "M05", "Anlatım ve altyazı metnini eşleştir.")
        exp.extend((i, start + x, start + y, t) for x, y, t in sc["altyazi"])
        for j, (step, x) in enumerate(zip(s["adimlar"], sc["adimlar"])):
            nxt = (
                sc["adimlar"][j + 1]["bas"]
                if j + 1 < len(sc["adimlar"])
                else end - start
            )
            pause = step.get("dusun", 0)
            if (
                x["ses"] <= 0
                or x["cizim"] > x["ses"] + 0.034
                or nxt - x["bas"] - x["ses"] < pause - 0.034
            ):
                bad(i, "M06", f"Adım {j + 1} çizim ve cevap süresini düzelt.")
            if pause and not any(
                abs(b - a - pause) < 0.034
                and a >= x["bas"] + x["ses"] - 0.034
                and b <= nxt + 0.034
                for a, b in sc["sayac"]
            ):
                bad(i, "M07", "Soru sayacını eşleştir.")

        def sample(t):
            raw = cmd(
                "ffmpeg",
                "-v",
                "error",
                "-ss",
                str(t),
                "-i",
                video,
                "-frames:v",
                "1",
                "-vf",
                "scale=480:270,crop=480:184:0:25",
                "-pix_fmt",
                "gray",
                "-f",
                "rawvideo",
                "-",
            ).stdout
            return Image.frombytes("L", (480, 184), raw)

        early = sample(start + 0.2)
        late = sample(end - 0.4)
        delta = ImageStat.Stat(ImageChops.difference(early, late)).mean[0]
        r["sahneler"][i - 1].update(bas=round(start, 3), kare_farki=round(delta, 2))
        if ImageStat.Stat(late).stddev[0] < 4 or delta < 0.4:
            bad(i, "M08", "Boş veya değişmeyen tahta örneğini incele.")
    if abs(prev - duration) > 0.034 or len(cues) != len(exp):
        bad(0, "M09", "SRT sayısı veya toplam süre hatalı.")
    last = 0
    for (i, x, y, t), (a, b, c) in zip(exp, cues):
        if (
            a < last
            or b <= a
            or abs(x - a) > 0.034
            or abs(b - y) > 0.034
            or norm(c) != norm(t)
            or len(c.splitlines()) > 2
            or len(c) / (b - a) > 20
        ):
            bad(i, "M10", "SRT zamanını, metnini ve okunma hızını düzelt.")
        last = b
    r["video"] = {
        "sure": duration,
        "lufs": loud,
        "tepe": peak,
        "altyazi": len(cues),
        "sha256": sha(video),
    }


def decide(r):
    hard = [x for x in r["bulgular"] if x["zorunlu"]]
    r["duzelt"] = sorted({x["sahne"] for x in hard})
    r["karar"] = "DUZELT" if hard or r["puan"] < r["esik"] else "OTOMATIK_KONTROL_GECTI"
    return int(r["karar"] == "DUZELT")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("ders", type=Path)
    for x in ["video", "zaman", "srt", "rapor"]:
        p.add_argument("--" + x, type=Path, required=x == "rapor")
    a = p.parse_args()
    if any([a.video, a.zaman, a.srt]) and not all([a.video, a.zaman, a.srt]):
        p.error("MP4, zaman ve SRT birlikte gerekli")
    if a.rapor.resolve() in [
        x.resolve() for x in (a.ders, a.video, a.zaman, a.srt) if x
    ]:
        p.error("Ayrı rapor yolu gerekli")
    try:
        import yaml

        d = yaml.safe_load(a.ders.read_text(encoding="utf-8"))
        r = plan(d, a.ders.parent)
        r["ders_sha256"] = sha(a.ders)
        if a.video:
            film(d, r, a.video, a.zaman, a.srt)
        rc = decide(r)
    except Exception as e:
        rc = 2
        r = {"karar": "OLCULEMEDI", "hata": str(e)[:250]}
    a.rapor.parent.mkdir(parents=True, exist_ok=True)
    from tempfile import NamedTemporaryFile

    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=a.rapor.parent, delete=False
    ) as tmp:
        json.dump(r, tmp, ensure_ascii=False, indent=2, allow_nan=False)
    Path(tmp.name).replace(a.rapor)
    print(
        {
            k: v
            for k, v in r.items()
            if k in ("puan", "karar", "duzelt", "sekil", "video", "hata")
        }
    )
    return rc


if __name__ == "__main__":
    sys.exit(main())
