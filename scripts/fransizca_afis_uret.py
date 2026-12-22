#!/usr/bin/env python3
"""Fransızca afiş / pano Markdown belgelerini tam CSS3 + SVG + illüstrasyon desteğiyle A4 PDF ve PNG'ye derler.

Öncelikle sistemdeki Google Chrome / Chromium (Playwright) motorunu kullanarak 3B parlak kapsül başlıkları,
gölgeleri, tam sayfa illüstrasyon arka planlarını ve SVG yılan (serpantin) oyun yollarını kayıpsız basar;
tarayıcı bulunamazsa WeasyPrint yedek motoruna düşer.

Kullanım:
  python3 scripts/fransizca_afis_uret.py assets/fransizca-oyun-afisi-sablon.md --cikti AFIS.pdf [--png AFIS.png] [--turkce yok]
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path


def on_bilgi_ayir(md_metin: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", md_metin, flags=re.S)
    if not m:
        return meta, md_metin
    for satir in m.group(1).splitlines():
        if ":" in satir:
            k, v = satir.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, md_metin[m.end():]


TURKCE_GIZLE = "<style>.tr{display:none !important}</style>"


def md_den_html(md_yol: Path, turkce: str | None = None) -> tuple[dict[str, str], str]:
    import markdown

    ham = md_yol.read_text(encoding="utf-8")
    meta, govde = on_bilgi_ayir(ham)
    govde = re.sub(r"~~(.+?)~~", r"<del>\1</del>", govde)
    html_govde = markdown.markdown(
        govde,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list", "md_in_html"],
        output_format="html5",
    )
    baslik = meta.get("baslik", md_yol.stem)
    secim = (turkce or meta.get("turkce", "var")).strip().lower()
    if secim not in ("var", "yok"):
        raise ValueError(f"turkce alanı 'var' ya da 'yok' olmalı: {secim!r}")
    gizle = TURKCE_GIZLE if secim == "yok" else ""
    tam_html = (
        "<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'>"
        f"<title>{baslik}</title></head><body>{html_govde}{gizle}</body></html>"
    )
    return meta, tam_html


def uret_pdf_ve_png(
    md_yol: Path, pdf_yol: Path, png_yol: Path | None = None, turkce: str | None = None
) -> str:
    meta, tam_html = md_den_html(md_yol, turkce)
    yatay = meta.get("yon", "yatay").strip().lower() in ("yatay", "landscape")
    genislik_mm = "297mm" if yatay else "210mm"
    yukseklik_mm = "210mm" if yatay else "297mm"
    vp_w, vp_h = (1123, 794) if yatay else (794, 1123)

    taban_dizin = md_yol.resolve().parent
    pdf_yol.parent.mkdir(parents=True, exist_ok=True)
    if png_yol is not None:
        png_yol.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".html",
        dir=str(taban_dizin),
        prefix=".gecici_afis_",
        encoding="utf-8",
        delete=True,
    ) as gecici:
        gecici.write(tam_html)
        gecici.flush()
        dosya_url = Path(gecici.name).as_uri()

        try:
            from playwright.sync_api import sync_playwright

            with sync_playwright() as p:
                tarayici = None
                for kanal in ("chrome", None):
                    try:
                        tarayici = (
                            p.chromium.launch(channel=kanal)
                            if kanal
                            else p.chromium.launch()
                        )
                        break
                    except Exception:
                        continue
                if tarayici is not None:
                    sayfa = tarayici.new_page(
                        viewport={"width": vp_w, "height": vp_h},
                        device_scale_factor=2,
                    )
                    sayfa.goto(dosya_url, wait_until="load")
                    sayfa.pdf(
                        path=str(pdf_yol),
                        width=genislik_mm,
                        height=yukseklik_mm,
                        print_background=True,
                        margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                        prefer_css_page_size=True,
                    )
                    if png_yol is not None:
                        sayfa.screenshot(path=str(png_yol), full_page=False)
                    tarayici.close()
                    return "playwright-chromium"
        except (ImportError, OSError) as exc:
            if png_yol is not None:
                raise RuntimeError("PNG için Playwright ve Chromium gerekli.") from exc
        if png_yol is not None:
            raise RuntimeError("Tarayıcı açılamadı. python -m playwright install chromium komutunu deneyin.")

        import weasyprint

        weasyprint.HTML(string=tam_html, base_url=str(taban_dizin)).write_pdf(str(pdf_yol))
        return "weasyprint"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("md", type=Path, help="Kaynak Markdown afiş dosyası")
    ap.add_argument("--cikti", "-o", type=Path, required=True, help="Hedef PDF yolu")
    ap.add_argument("--png", type=Path, default=None, help="İsteğe bağlı yüksek çözünürlüklü PNG önizleme yolu")
    ap.add_argument(
        "--turkce",
        choices=("var", "yok"),
        default=None,
        help="yok: class='tr' içindeki Türkçe ipuçlarını çıktıdan kaldırır (varsayılan: ön bilgideki 'turkce', o da yoksa var)",
    )
    args = ap.parse_args()
    try:
        motor = uret_pdf_ve_png(args.md, args.cikti, args.png, args.turkce)
    except ImportError as e:
        print(f"Afiş aracı eksik veya yüklenemedi ({e.name}). "
              "Aynı Python ortamında python -m pip install Markdown playwright ve "
              "python -m playwright install chromium çalıştırın. Ayrıntılar docs/kurulum.md.", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, RuntimeError) as e:
        print(f"Afiş üretilemedi. {e} Ayrıntılar docs/kurulum.md.", file=sys.stderr)
        return 2
    print(f"Üretildi ({motor}): {args.cikti}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
