"""Ders metnindeki mekânsal ilişkileri sahne gösterimleriyle karşılaştır."""

import math
import re
from pathlib import Path

# Yalnız açık anlatım hedefleri zorunludur. Terim listesi tek başına kanıt sayılmaz.
RULES = [
    (
        "derinlik",
        r"\b(?:ileriden\s+geriye|geriden\s+ileriye|önden\s+arkaya|arkadan\s+öne|kademelenme\w*|(?:savunma|derinlik)\s+kademeleri)\b",
        "Arazi üzerinde yönü ve sırayı göster. Her katmanı ilgili anlatım adımında işaretle.",
    ),
    (
        "yerlesim",
        r"\b(?:mevzilenme(?:nin|si|de|ye)?|mevzi\s+(?:seçimi|yerleşimi|düzeni)|araziye\s+yerleş\w*)\b",
        "Kaynakta açıklanan konum ilişkisini temsili arazi krokisinde sırayla işaretle.",
    ),
    (
        "yon",
        r"\b(?:sağ ve sol kanat\w*|önünde ve arkasında|iki hat arasında|kuzeyden güneye|doğudan batıya)\b",
        "Ortak bir kroki üzerinde yönü ve iki referans noktasını sırayla göster.",
    ),
]


def incele(s, no, root):
    steps = s["adimlar"]
    texts = [s.get("baslik_seridi", ""), s.get("ust", "") or ""] + [
        a["soyle"] for a in steps
    ]
    texts = [" ".join(t.split()) for t in texts]
    groups = {}
    for j, a in enumerate(steps):
        for tag in a.get("goster", []):
            groups.setdefault(tag, []).append(j)

    def ordered(keys):
        if not all(len(groups.get(k, [])) == 1 for k in keys):
            return False
        order = [groups[k][0] for k in keys]
        return all(a < b for a, b in zip(order, order[1:]))

    kind = s["tur"]
    markers = s.get("isaretler", [])
    image_ok = False
    if kind == "gorsel_kalem" and len(markers) >= 2 and s.get("dosya"):
        path = (Path(root) / s["dosya"]).resolve()
        if path.is_relative_to(Path(root).resolve()) and path.is_file():
            from PIL import Image

            with Image.open(path) as im:
                im.verify()
            points = [(p["x"], p["y"]) for p in markers]
            image_ok = (
                all(0.05 <= x <= 0.95 and 0.08 <= y <= 0.92 for x, y in points)
                and all(p.get("etiket", "").strip() for p in markers)
                and all(
                    math.dist(a, b) > 0.06
                    for j, a in enumerate(points)
                    for b in points[:j]
                )
                and ordered(["gorsel"] + [f"i{i + 1}" for i in range(len(markers))])
            )
    out = []
    for rule, pattern, action in RULES:
        hits = [
            (j, m.group())
            for j, t in enumerate(texts)
            if (m := re.search(pattern, t, re.I))
        ]
        if not hits:
            continue
        matched = image_ok
        count = len(s.get("kademeler", []))
        if rule == "derinlik":
            if kind == "kademeler":
                matched = bool(
                    count >= 2
                    and s.get("yon_etiket")
                    and ordered([f"k{i + 1}" for i in range(count)])
                )
            elif image_ok:
                matched = any(
                    all(
                        sign * (b[axis] - a[axis]) > 0.04
                        for a, b in zip(points, points[1:])
                    )
                    for axis in (0, 1)
                    for sign in (-1, 1)
                )
        out.append(
            dict(
                sahne=no,
                iliski=rule,
                kanit=hits[0][1],
                adimlar=[j - 1 for j, _ in hits if j >= 2],
                mevcut=kind,
                durum="yapi_uygun" if matched else "eksik",
                eylem=action,
            )
        )
    return out
