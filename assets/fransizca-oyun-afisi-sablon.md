---
baslik: "Mission : Pourquoi ? Alors ! — İllüstrasyonlu Sınıf Oyun Afişi (Jeu de plateau XL)"
tur: "pano"
seviye: "A1 — başlangıç"
yon: yatay
sayfa_tavan: 1
hedef: "DELF-A1 sözlü etkileşim · resimli yılan oyun tahtasıyla neden (parce que) ve sonuç (alors, donc) cümlesi kurma"
denetim: "2026-12-01 gemini-4-carbon"
---

<!-- Kaynak: Arketip 3 — İllüstrasyonlu sınıf oyun afişi (Jeu de plateau XL · oral A1). Arka plan ve 16 hikâye ikonu metinsiz 2B illüstrasyon, tüm Fransızca/okunuş/Türkçe metinler ve yılan (serpantin) 1..20 kare dizilimi vektörel HTML/CSS/SVG katmanıdır; böylece yapay zekâ yazım hatası veya kare numarası atlaması oluşmaz. ✍️ = A1 kelimeleriyle kurulan örnek cümleler. -->

<style>
@page { size: 297mm 210mm; margin: 0 !important; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body {
  margin: 0 !important; padding: 0 !important; border: none !important;
  width: 297mm; height: 210mm; overflow: hidden;
  font-family: "Trebuchet MS", "Avenir Next", "Nunito", "Helvetica Neue", Arial, sans-serif;
  font-size: 9.8pt; color: #16283a; line-height: 1.16;
}
.ustbilgi { display: none !important; }

.afis-tuval {
  position: relative; width: 297mm; height: 210mm;
  background: #dff3ff url("afis-gorsel/arka-plan.jpg") center center / cover no-repeat;
  padding: 2.6mm 3.8mm 2.6mm 3.8mm;
  display: flex; flex-direction: column; justify-content: space-between;
}

/* ── 1. ÜST KEMER: Ahşap/Parşömen Rozet + 3B Parlak Mavi Kapsül Başlık + Kırmızı Alt Şerit ── */
.kemer {
  position: relative; display: flex; align-items: center; justify-content: center;
  height: 19mm; z-index: 5;
}
.oyun-plaka {
  position: absolute; left: 8mm; top: .2mm; transform: rotate(-4deg);
  background: linear-gradient(180deg, #fffdf4 0%, #ffe4b5 100%);
  border: 2.2pt solid #6d3b16; border-radius: 3mm;
  box-shadow: 0 2.5px 0 #43220a, 0 4px 9px rgba(0,0,0,.28), 0 0 0 2px #ffffff;
  padding: 1mm 3.2mm; text-align: center; font-weight: 900; color: #2b1708;
  font-size: .92rem; line-height: 1.08;
}
.oyun-plaka small { display: block; font-size: .78rem; color: #7c2d12; font-weight: 800; }

.baslik-kapsul-sarma {
  position: relative; display: flex; flex-direction: column; align-items: center;
  margin-left: 14mm;
}
.kapsul-arma {
  position: absolute; left: -8.5mm; top: -.8mm; width: 15mm; height: 15mm;
  background: radial-gradient(circle at 35% 30%, #ffffff 0%, #e0f2fe 70%, #bae6fd 100%);
  border: 2.4pt solid #0c4a6e; border-radius: 50%;
  box-shadow: 0 3px 8px rgba(0,0,0,.32), 0 0 0 2px #fff;
  display: flex; align-items: center; justify-content: center; z-index: 6;
}
.kapsul-arma img { width: 11.2mm; height: 11.2mm; object-fit: contain; }

.mavi-kapsul {
  background: linear-gradient(180deg, #5cc8ff 0%, #1d74d8 46%, #0b4699 52%, #082f6e 100%);
  border: 2.4pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 4px 12px rgba(5, 29, 77, .48), inset 0 2px 3px rgba(255,255,255,.75);
  padding: 1.1mm 10.5mm 2.1mm 10.5mm;
}
.mavi-kapsul h1 {
  margin: 0 !important; padding: 0 !important; border: none !important;
  font-size: 1.52rem !important; font-weight: 900; font-style: italic; letter-spacing: .2px;
  color: #ffffff !important;
  text-shadow: 0 2px 0 #041e42, 0 -1px 0 #041e42, 2px 0 0 #041e42, -2px 0 0 #041e42, 0 3px 6px rgba(0,0,0,.45);
}
.mavi-kapsul h1 span.sari { color: #ffe14d; }

.kirmizi-serit {
  margin-top: -2mm; z-index: 7;
  background: linear-gradient(180deg, #ff6b6b 0%, #dc2626 50%, #991b1b 100%);
  border: 1.6pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 2.5px 6px rgba(0,0,0,.32);
  padding: .4mm 5.5mm; color: #ffffff; font-weight: 800; font-size: .8rem; white-space: nowrap;
}

.sag-ust-etiket {
  position: absolute; right: 3mm; top: .8mm; transform: rotate(3deg);
  background: linear-gradient(180deg, #38bdf8 0%, #0369a1 100%);
  border: 2pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 3px 8px rgba(0,0,0,.28);
  padding: .9mm 3.4mm; color: #fff; font-weight: 900; font-size: .82rem; text-align: center;
}

/* ── 2. ANA 3 SÜTUNLU GÖVDE ── */
.afis-govde {
  display: grid; grid-template-columns: 54mm 168mm 63.4mm; column-gap: 2mm;
  align-items: start; height: 141mm; z-index: 4;
}

/* Parlak 3B Başlıklı Kart Çerçevesi */
.cam-kart {
  position: relative; background: rgba(255, 255, 255, .95);
  border: 2pt solid #ffffff; border-radius: 3.4mm;
  box-shadow: 0 3px 10px rgba(12, 38, 74, .22), 0 0 0 1pt rgba(29, 116, 216, .28);
  padding: 4.5mm 2mm 1.3mm 2mm; margin-top: 2.9mm; margin-bottom: 1.7mm;
}
.kart-hap {
  position: absolute; top: -3mm; left: 2mm; right: 2mm; height: 6mm;
  border: 1.5pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 2px 5px rgba(0,0,0,.26), inset 0 1.5px 2px rgba(255,255,255,.65);
  display: flex; align-items: center; padding: 0 2.2mm 0 7mm;
  color: #ffffff; font-weight: 900; font-size: .82rem; white-space: nowrap;
}
.hap-mavi { background: linear-gradient(180deg, #38bdf8 0%, #0284c7 52%, #075985 100%); }
.hap-mor { background: linear-gradient(180deg, #c084fc 0%, #7e22ce 52%, #4c1d95 100%); }
.hap-yesil { background: linear-gradient(180deg, #4ade80 0%, #15803d 52%, #14532d 100%); }
.hap-lacivert { background: linear-gradient(180deg, #60a5fa 0%, #1e40af 52%, #172554 100%); }
.hap-pembe { background: linear-gradient(180deg, #f472b6 0%, #be185d 52%, #831843 100%); }

.hap-ikon {
  position: absolute; left: -.8mm; top: -.8mm; width: 7mm; height: 7mm;
  border-radius: 50%; background: #ffffff; border: 1.5pt solid currentColor;
  box-shadow: 0 1.5px 4px rgba(0,0,0,.28);
  display: flex; align-items: center; justify-content: center; font-size: .84rem;
}
.hap-ikon img { width: 5mm; height: 5mm; object-fit: contain; }

.madde-liste { list-style: none; margin: 0; padding: 0; }
.madde-liste li { display: flex; align-items: flex-start; gap: 1.1mm; margin: .45mm 0; font-size: .82rem; line-height: 1.15; }
.tik {
  flex: 0 0 3.5mm; width: 3.5mm; height: 3.5mm; border-radius: 50%;
  background: linear-gradient(180deg, #4ade80 0%, #15803d 100%);
  color: #fff; font-size: .62rem; font-weight: 900; display: inline-flex; align-items: center; justify-content: center; margin-top: .2mm;
}
.mor-nokta {
  flex: 0 0 2.5mm; width: 2.5mm; height: 2.5mm; border-radius: 50%;
  background: #7e22ce; margin-top: .9mm;
}
.adim-no {
  flex: 0 0 3.7mm; width: 3.7mm; height: 3.7mm; border-radius: 50%;
  background: linear-gradient(180deg, #4ade80 0%, #15803d 100%);
  color: #fff; font-size: .66rem; font-weight: 900; display: inline-flex; align-items: center; justify-content: center;
}

.ok { color: #475569; font-size: .8rem; font-weight: 600; }
.pq { color: #c2410c; font-weight: 900; }
.al { color: #1d4ed8; font-weight: 900; }
.dc { color: #15803d; font-weight: 900; }
.k { color: #1d4ed8; font-weight: 800; border-bottom: 1.2pt solid #1d4ed8; padding: 0 .4mm; }   /* renk kodu: Sınaç ogretim.md «Ortak dil» */
.f { color: #b91c1c; font-weight: 800; border-bottom: 1.2pt solid #b91c1c; padding: 0 .4mm; }
.g { color: #15803d; font-weight: 800; border-bottom: 1.2pt solid #15803d; padding: 0 .4mm; }

/* ── 3. ORTA YILAN (SERPANTİN) OYUN TAHTASI + SVG KIVRIMLI MAVİ YOL + AHŞAP TABELALAR ── */
.tahta-cerceve {
  position: relative; width: 168mm; height: 140mm;
  padding: 2.4mm 5.2mm 2.4mm 5.2mm;
}
.yilan-yol-svg {
  position: absolute; inset: 0; width: 100%; height: 100%; z-index: 1; pointer-events: none;
}
.ahsap-tabela {
  position: absolute; z-index: 8;
  background: linear-gradient(180deg, #e5933a 0%, #b8621b 52%, #85420e 100%);
  border: 1.8pt solid #4a2103; border-radius: 1.8mm;
  box-shadow: 0 2.5px 6px rgba(0,0,0,.38), inset 0 1px 1px rgba(255,255,255,.45);
  color: #ffffff; font-weight: 900; font-size: .78rem; letter-spacing: .3px;
  padding: .5mm 2.2mm; text-shadow: 0 1.2px 0 #3b1a02;
}
.tabela-depart { left: -2.2mm; top: -1.8mm; transform: rotate(-10deg); }
.tabela-arrivee { right: -1.8mm; bottom: -1.8mm; transform: rotate(-6deg); background: linear-gradient(180deg, #ef8f2f 0%, #b45309 55%, #78350f 100%); }

.tahta-izgara {
  position: relative; z-index: 3; display: flex; flex-direction: column; justify-content: space-between;
  height: 100%;
}
.yilan-satir { display: flex; gap: 1.8mm; height: 25.2mm; }
.yilan-satir.ters { flex-direction: row-reverse; }

.kare {
  position: relative; flex: 1;
  background: linear-gradient(180deg, #ffffff 0%, #fffdf4 72%, #eef7ff 100%);
  border: 1.8pt solid #1d6fb8; border-radius: 3.2mm;
  box-shadow: 0 2px 5px rgba(8, 42, 84, .24), inset 0 0 0 1.1pt #ffffff;
  padding: .8mm 1.1mm .7mm 1.3mm;
  display: flex; flex-direction: column; justify-content: space-between; overflow: hidden;
}
.kare.defi {
  background: linear-gradient(180deg, #fff9c4 0%, #ffe066 58%, #f59e0b 100%);
  border-color: #b45309;
}
.kare .no {
  display: flex; align-items: flex-start; gap: 1mm; z-index: 2;
}
.sayi-rozet {
  flex: 0 0 4.8mm; width: 4.8mm; height: 4.8mm; border-radius: 50%;
  background: radial-gradient(circle at 32% 28%, #ff7b7b 0%, #dc2626 58%, #7f1d1d 100%);
  border: 1.1pt solid #ffffff; box-shadow: 0 1.5px 3px rgba(0,0,0,.32);
  color: #ffffff; font-weight: 900; font-size: .78rem;
  display: inline-flex; align-items: center; justify-content: center;
}
.kare-metin { flex: 1; font-size: .84rem; line-height: 1.1; color: #0f2942; }
.kare-metin b { font-size: .88rem; color: #082038; }
.defi .kare-metin b { color: #7c2d12; }
.kare-alt {
  display: flex; align-items: flex-end; justify-content: space-between; gap: .6mm; margin-top: -.8mm;
}
.kare-tr { font-size: .78rem; color: #334155; font-weight: 600; line-height: 1.06; max-width: 60%; }
.defi .kare-tr { color: #451a03; font-weight: 800; }
.kare-resim { width: 12.8mm; height: 12.8mm; object-fit: contain; flex-shrink: 0; filter: drop-shadow(0 1.5px 2px rgba(0,0,0,.2)); }

/* ── 4. SAĞ SÖZLÜK VE BAĞLAÇ KARTLARI ── */
.alt-hap {
  border-radius: 999px; color: #fff; font-weight: 900; font-size: .78rem;
  padding: .3mm 2.2mm; margin: .5mm 0 .4mm; text-align: center;
  box-shadow: 0 1px 3px rgba(0,0,0,.2);
}
.ah-mavi { background: linear-gradient(180deg, #29b6f6 0%, #0277bd 100%); }
.ah-pembe { background: linear-gradient(180deg, #ec407a 0%, #ad1457 100%); }

table.kw { width: 100%; table-layout: fixed; border-collapse: collapse; margin: 0 !important; font-size: .8rem !important; }
table.kw th { display: none; }
table.kw td {
  padding: .24mm .4mm !important; border-bottom: .35pt solid #e2e8f0; vertical-align: middle;
  overflow-wrap: normal; word-break: normal; hyphens: none; text-indent: 0 !important; line-height: 1.12;
}
table.kw td.ik { width: 5mm; text-align: center; padding: .1mm !important; }
table.kw td.ik img { width: 4.4mm; height: 4.4mm; object-fit: contain; display: block; }
table.kw td.f2 { font-weight: 800; color: #0f3d56; }
table.kw td.t { color: #1e293b; text-align: right; font-weight: 700; }
.m { color: #1d4ed8; font-weight: 900; } .d { color: #be123c; font-weight: 900; }

.baglac-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: .9mm; margin-top: .5mm; }
.b-sutun { background: #f8fafc; border: .7pt solid #cbd5e1; border-radius: 1.8mm; padding: .5mm .7mm; font-size: .76rem; line-height: 1.12; }
.b-bas { border-radius: 999px; color: #fff; font-weight: 900; font-size: .74rem; text-align: center; padding: .2mm .5mm; margin-bottom: .35mm; }

/* ── 5. ALT ŞERİT (Sol alt çanta/harita/pusula illüstrasyonunu açık bırakır!) ── */
.alt-serit {
  margin-left: 46mm; height: 39.8mm; z-index: 5;
  display: grid; grid-template-columns: 89mm 75mm 75.4mm; column-gap: 2mm; align-items: stretch;
}
.alt-kart {
  position: relative; background: rgba(255, 255, 255, .96);
  border: 2pt solid #ffffff; border-radius: 3.4mm;
  box-shadow: 0 3px 10px rgba(0,0,0,.25);
  padding: 4.5mm 1.8mm 1.2mm 1.8mm; margin-top: 2.7mm;
  display: flex; flex-direction: column; justify-content: space-between;
}
.diyalog-sahne { display: flex; align-items: center; gap: .8mm; height: 100%; }
.karakter { width: 13mm; height: 25.5mm; object-fit: contain; flex-shrink: 0; }
table.dlg { width: 100%; border-collapse: collapse; margin: 0 !important; font-size: .78rem !important; }
table.dlg td { padding: .22mm .5mm !important; vertical-align: top; line-height: 1.12; overflow-wrap: normal; word-break: normal; hyphens: none; }
table.dlg td:first-child { width: 5.8mm; white-space: nowrap; }
.rol-a, .rol-b {
  display: inline-block; padding: 0 1.2mm; border-radius: 999px; font-weight: 900; font-size: .72rem;
}
.rol-a { background: #f472b6; color: #fff; }
.rol-b { background: #fde047; color: #713f12; }

.defi-satir { font-size: .79rem; margin: .3mm 0; line-height: 1.14; }
.kutu-tik {
  display: inline-block; width: 2.8mm; height: 2.8mm; border: 1pt solid #be185d;
  border-radius: .6mm; background: #fdf2f8; vertical-align: -1px; margin-right: .7mm;
}
.bos { display: inline-block; width: 12mm; border-bottom: 1pt solid #be185d; height: .88em; vertical-align: bottom; }
.cvp {
  font-size: .76rem; color: #334155; background: #fdf2f8; border-radius: 1.2mm;
  padding: .35mm 1mm; border-top: .8pt dashed #f472b6;
}
</style>

<div class="afis-tuval">

<div class="kemer">
  <div class="oyun-plaka">Jeu de plateau<small>(oral – A1)</small></div>
  <div class="baslik-kapsul-sarma">
    <div class="kapsul-arma"><img src="afis-gorsel/ikon-ampul.png" alt="Neden ve sonuç ampul simgesi"></div>
    <div class="mavi-kapsul"><h1>1. Mission : <span class="sari">Pourquoi ? Alors !</span></h1></div>
    <div class="kirmizi-serit">Şekil 1 · Yılan oyun yolu (1–20) · Neden ve sonuç : parce que • alors • donc (A1)</div>
  </div>
  <div class="sag-ust-etiket">Activité orale<br><small>15–20 dk</small></div>
</div>

<div class="afis-govde">

  <div>
    <div class="cam-kart">
      <div class="kart-hap hap-mavi"><span class="hap-ikon" style="color:#0284c7">🎯</span>Objectifs · Amaç</div>
      <ul class="madde-liste">
        <li><span class="tik">✓</span><span>Durumu söyleme: <b>J'ai faim</b> <span class="ok">/je fen/</span> (Acıktım).</span></li>
        <li><span class="tik">✓</span><span><b>Pourquoi ?</b> <span class="ok">/purkua/</span> (Neden?) sorusu sorma.</span></li>
        <li><span class="tik">✓</span><span><span class="pq">parce que</span> <span class="ok">/pars kö/</span> (çünkü) ile neden kurma.</span></li>
        <li><span class="tik">✓</span><span><span class="al">alors</span> · <span class="dc">donc</span> <span class="ok">/alor · donk/</span> ile sonuç bağlama.</span></li>
      </ul>
    </div>

    <div class="cam-kart">
      <div class="kart-hap hap-mor"><span class="hap-ikon" style="color:#7e22ce"><img src="afis-gorsel/ikon-diyalog.png" alt="Soru balonu simgesi"></span>Questions du prof.</div>
      <ul class="madde-liste">
        <li><span class="mor-nokta"></span><span><b>Pourquoi tu restes ici ?</b> <span class="ok">/purkua tü rest isi/</span> Neden?</span></li>
        <li><span class="mor-nokta"></span><span><b>Tu as faim ? Que fais-tu ?</b> <span class="ok">/tü a fen · kö fe tü/</span> Ne yaparsın?</span></li>
        <li><span class="mor-nokta"></span><span><b>Il pleut ! Alors ?</b> <span class="ok">/il plö · alor/</span> Yağmur var! O zaman?</span></li>
        <li><span class="mor-nokta"></span><span><b>Qu'est-ce que tu prends ?</b> <span class="ok">/keskö tü pran/</span> Ne alırsın?</span></li>
      </ul>
    </div>

    <div class="cam-kart">
      <div class="kart-hap hap-yesil"><span class="hap-ikon" style="color:#15803d">⚙️</span>Déroulement · Oyun</div>
      <ul class="madde-liste">
        <li><span class="adim-no">1</span><span>3–4 kişilik grup kurun, zarı atıp ilerleyin.</span></li>
        <li><span class="adim-no">2</span><span>Karedeki Fransızca durumu sesli okuyun.</span></li>
        <li><span class="adim-no">3</span><span><span class="pq">parce que</span> ya da <span class="al">alors</span>/<span class="dc">donc</span> ekleyin.</span></li>
        <li><span class="adim-no">4</span><span>Sarı <b>Défi !</b> karesinde ikili görev yapın!</span></li>
      </ul>
    </div>
  </div>

  <div class="tahta-cerceve">
    <div class="ahsap-tabela tabela-depart">DÉPART</div>
    <div class="ahsap-tabela tabela-arrivee">🏁 ARRIVÉE</div>

    <svg class="yilan-yol-svg" viewBox="0 0 1680 1400" preserveAspectRatio="none" aria-hidden="true">
      <path d="M 38 150 H 1626 C 1666 150, 1666 425, 1626 425 H 54 C 14 425, 14 700, 54 700 H 1626 C 1666 700, 1666 975, 1626 975 H 54 C 14 975, 14 1250, 54 1250 H 1642"
            fill="none" stroke="#ffffff" stroke-width="86" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 38 150 H 1626 C 1666 150, 1666 425, 1626 425 H 54 C 14 425, 14 700, 54 700 H 1626 C 1666 700, 1666 975, 1626 975 H 54 C 14 975, 14 1250, 54 1250 H 1642"
            fill="none" stroke="#0b4699" stroke-width="70" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 38 150 H 1626 C 1666 150, 1666 425, 1626 425 H 54 C 14 425, 14 700, 54 700 H 1626 C 1666 700, 1666 975, 1626 975 H 54 C 14 975, 14 1250, 54 1250 H 1642"
            fill="none" stroke="#2997ff" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 38 150 H 1626 C 1666 150, 1666 425, 1626 425 H 54 C 14 425, 14 700, 54 700 H 1626 C 1666 700, 1666 975, 1626 975 H 54 C 14 975, 14 1250, 54 1250 H 1642"
            fill="none" stroke="#bae6fd" stroke-width="7" stroke-dasharray="18 16" stroke-linecap="round"/>
    </svg>

    <div class="tahta-izgara">
      <div class="yilan-satir">
        <div class="kare"><div class="no"><span class="sayi-rozet">1</span><div class="kare-metin">✍️ <b>J'ai faim !</b><br><span class="ok">/je fen/</span></div></div><div class="kare-alt"><span class="kare-tr">Acıktım!</span><img class="kare-resim" src="afis-gorsel/ikon-sandvic.png" alt="Sandviç görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">2</span><div class="kare-metin">✍️ <b>Il pleut !</b><br><span class="ok">/il plö/</span></div></div><div class="kare-alt"><span class="kare-tr">Yağmur var!</span><img class="kare-resim" src="afis-gorsel/ikon-semsiye.png" alt="Şemsiye görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">3</span><div class="kare-metin"><b>Pourquoi… ?</b><br><span class="ok">/purkua/</span></div></div><div class="kare-alt"><span class="kare-tr">Soru sor!</span><img class="kare-resim" src="afis-gorsel/ikon-diyalog.png" alt="Soru balonu görseli"></div></div>
        <div class="kare defi"><div class="no"><span class="sayi-rozet">4</span><div class="kare-metin"><b>Défi !</b> <span class="ok">/defi/</span><br><b>Parce qu'il…</b></div></div><div class="kare-alt"><span class="kare-tr">Sesliyle kur!</span><img class="kare-resim" src="afis-gorsel/ikon-ampul.png" alt="Görev ampul görseli"></div></div>
      </div>

      <div class="yilan-satir ters">
        <div class="kare"><div class="no"><span class="sayi-rozet">5</span><div class="kare-metin">✍️ <b>J'ai soif !</b><br><span class="ok">/je suaf/</span></div></div><div class="kare-alt"><span class="kare-tr">Susadım!</span><img class="kare-resim" src="afis-gorsel/ikon-su.png" alt="Su şişesi görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">6</span><div class="kare-metin">✍️ <b>Il fait froid.</b><br><span class="ok">/il fe frua/</span></div></div><div class="kare-alt"><span class="kare-tr">Hava soğuk.</span><img class="kare-resim" src="afis-gorsel/ikon-manto.png" alt="Manto ve atkı görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">7</span><div class="kare-metin">✍️ <b>En retard !</b><br><span class="ok">/an rötar/</span></div></div><div class="kare-alt"><span class="kare-tr">Geç kaldım!</span><img class="kare-resim" src="afis-gorsel/ikon-saat.png" alt="Çalar saat görseli"></div></div>
        <div class="kare defi"><div class="no"><span class="sayi-rozet">8</span><div class="kare-metin"><b>Défi ! Dialogue</b><br><span class="ok">/diyalog/</span></div></div><div class="kare-alt"><span class="kare-tr">İkili konuş!</span><img class="kare-resim" src="afis-gorsel/ikon-diyalog.png" alt="İkili diyalog görseli"></div></div>
      </div>

      <div class="yilan-satir">
        <div class="kare"><div class="no"><span class="sayi-rozet">9</span><div class="kare-metin">✍️ <b>Il fait beau !</b><br><span class="ok">/il fe bo/</span></div></div><div class="kare-alt"><span class="kare-tr">Hava güzel!</span><img class="kare-resim" src="afis-gorsel/ikon-gunes.png" alt="Güneş görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">10</span><div class="kare-metin">✍️ <b>Je suis malade.</b><br><span class="ok">/jö süi malad/</span></div></div><div class="kare-alt"><span class="kare-tr">Hastayım.</span><img class="kare-resim" src="afis-gorsel/ikon-doktor.png" alt="Stetoskop görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">11</span><div class="kare-metin"><b>… <span class="al">alors</span> …</b><br><span class="ok">/alor/</span></div></div><div class="kare-alt"><span class="kare-tr">O zaman…</span><img class="kare-resim" src="afis-gorsel/ikon-cay.png" alt="Sıcak çay kupası görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">12</span><div class="kare-metin">✍️ <b>Un examen !</b><br><span class="ok">/ön egzamen/</span></div></div><div class="kare-alt"><span class="kare-tr">Sınavım var!</span><img class="kare-resim" src="afis-gorsel/ikon-kitap.png" alt="Kitap yığını görseli"></div></div>
      </div>

      <div class="yilan-satir ters">
        <div class="kare defi"><div class="no"><span class="sayi-rozet">13</span><div class="kare-metin"><b>Défi !</b> Change<br><span class="ok">/şanj/</span></div></div><div class="kare-alt"><span class="kare-tr">alors → donc!</span><img class="kare-resim" src="afis-gorsel/ikon-ampul.png" alt="Dönüştürme ampul görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">14</span><div class="kare-metin">✍️ <b>Pas de bus !</b><br><span class="ok">/pa dö büs/</span></div></div><div class="kare-alt"><span class="kare-tr">Otobüs yok!</span><img class="kare-resim" src="afis-gorsel/ikon-otobus.png" alt="Kırmızı otobüs görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">15</span><div class="kare-metin">✍️ <b>Il neige !</b><br><span class="ok">/il nej/</span></div></div><div class="kare-alt"><span class="kare-tr">Kar yağıyor!</span><img class="kare-resim" src="afis-gorsel/ikon-soguk.png" alt="Termometre ve kar tanesi"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">16</span><div class="kare-metin">✍️ <b>J'aime le sport.</b><br><span class="ok">/jem lö spor/</span></div></div><div class="kare-alt"><span class="kare-tr">Spor severim.</span><img class="kare-resim" src="afis-gorsel/ikon-bisiklet.png" alt="Bisiklet görseli"></div></div>
      </div>

      <div class="yilan-satir">
        <div class="kare"><div class="no"><span class="sayi-rozet">17</span><div class="kare-metin">✍️ <b>Mal aux pieds !</b><br><span class="ok">/mal o piye/</span></div></div><div class="kare-alt"><span class="kare-tr">Ayağım ağrıyor.</span><img class="kare-resim" src="afis-gorsel/ikon-ayakkabi.png" alt="Yürüyüş ayakkabısı görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">18</span><div class="kare-metin"><b>… <span class="dc">donc</span> …</b><br><span class="ok">/donk/</span></div></div><div class="kare-alt"><span class="kare-tr">Bu yüzden…</span><img class="kare-resim" src="afis-gorsel/ikon-cay.png" alt="Dinlenme çayı görseli"></div></div>
        <div class="kare"><div class="no"><span class="sayi-rozet">19</span><div class="kare-metin">✍️ <b>Il fait chaud !</b><br><span class="ok">/il fe şo/</span></div></div><div class="kare-alt"><span class="kare-tr">Hava sıcak!</span><img class="kare-resim" src="afis-gorsel/ikon-gunes.png" alt="Parlak güneş görseli"></div></div>
        <div class="kare defi"><div class="no"><span class="sayi-rozet">20</span><div class="kare-metin"><b>Mission finale !</b><br><span class="ok">/misyon final/</span></div></div><div class="kare-alt"><span class="kare-tr">2 cümle kur!</span><img class="kare-resim" src="afis-gorsel/ikon-kupa.png" alt="Altın kupa görseli"></div></div>
      </div>
    </div>
  </div>

  <div>
    <div class="cam-kart">
      <div class="kart-hap hap-lacivert"><span class="hap-ikon" style="color:#1e40af">📖</span>Vocabulaire · Sözlük</div>

      <div class="alt-hap ah-mavi">Les situations · Durumlar</div>
      <table class="kw">
        <colgroup><col style="width:9%"><col style="width:57%"><col style="width:34%"></colgroup>
        <tbody>
          <tr><td class="ik"><img src="afis-gorsel/ikon-sandvic.png" alt="Sandviç"></td><td class="f2">avoir faim <span class="ok">/avuar fen/</span></td><td class="t">acıkmak</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-su.png" alt="Su"></td><td class="f2">avoir soif <span class="ok">/avuar suaf/</span></td><td class="t">susamak</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-saat.png" alt="Saat"></td><td class="f2">en retard <span class="ok">/an rötar/</span></td><td class="t">geç kalmak</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-doktor.png" alt="Stetoskop"></td><td class="f2">être malade <span class="ok">/etr malad/</span></td><td class="t">hasta olmak</td></tr>
        </tbody>
      </table>

      <div class="alt-hap ah-pembe">Les actions · Ne yaparım?</div>
      <table class="kw">
        <colgroup><col style="width:9%"><col style="width:57%"><col style="width:34%"></colgroup>
        <tbody>
          <tr><td class="ik"><img src="afis-gorsel/ikon-semsiye.png" alt="Şemsiye"></td><td class="f2"><span class="m">un</span> parapluie <span class="ok">/paraplüi/</span></td><td class="t">şemsiye</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-manto.png" alt="Manto"></td><td class="f2"><span class="m">un</span> manteau <span class="ok">/ön manto/</span></td><td class="t">palto</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-cay.png" alt="Çay"></td><td class="f2"><span class="d">une</span> tisane <span class="ok">/ün tizan/</span></td><td class="t">bitki çayı</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-kitap.png" alt="Kitap"></td><td class="f2">étudier <span class="ok">/etüdye/</span></td><td class="t">çalışmak</td></tr>
          <tr><td class="ik"><img src="afis-gorsel/ikon-bisiklet.png" alt="Bisiklet"></td><td class="f2">du vélo <span class="ok">/dü velo/</span></td><td class="t">bisiklet</td></tr>
        </tbody>
      </table>
    </div>

    <div class="cam-kart" style="margin-bottom:0">
      <div class="kart-hap hap-lacivert"><span class="hap-ikon" style="color:#1e40af">❗</span>Parce que / Alors / Donc</div>
      <div class="baglac-3">
        <div class="b-sutun"><div class="b-bas" style="background:#ea580c">parce que</div><b>+ NEDEN</b><br><i>çünkü</i><br><span class="ok">/pars kö/</span><br><b>parce qu'il</b></div>
        <div class="b-sutun"><div class="b-bas" style="background:#1d4ed8">alors</div><b>+ SONUÇ</b><br><i>o zaman</i><br><span class="ok">/alor/</span><br>sözlü dilde</div>
        <div class="b-sutun"><div class="b-bas" style="background:#15803d">donc</div><b>+ SONUÇ</b><br><i>bu yüzden</i><br><span class="ok">/donk/</span><br>sonuç bağlar</div>
      </div>
    </div>
  </div>

</div>

<div class="alt-serit">
  <div class="alt-kart">
    <div class="kart-hap hap-mavi"><span class="hap-ikon" style="color:#0284c7">💬</span>Exemple de dialogue · Çözülmüş Örnek</div>
    <div class="diyalog-sahne">
      <img class="karakter" src="afis-gorsel/ogrenci-erkek.png" alt="Soru soran erkek öğrenci">
      <table class="dlg">
        <tr><td><span class="rol-a">A</span></td><td><b>Pourquoi tu prends un parapluie ?</b> <span class="ok">/purkua tü pran ön paraplüi/</span> · Neden şemsiye?</td></tr>
        <tr><td><span class="rol-b">B</span></td><td><b><span class="pq">Parce qu'</span>il pleut !</b> <span class="ok">/pars kil plö/</span> · Çünkü yağmur yağıyor!</td></tr>
        <tr><td><span class="rol-a">A</span></td><td><b>Et tu sors ?</b> <span class="ok">/e tü sor/</span> · Peki dışarı çıkıyor musun?</td></tr>
        <tr><td><span class="rol-b">B</span></td><td><b>Il fait froid, <span class="al">alors</span> je mets mon manteau.</b> <span class="ok">/il fe frua alor jö me mon manto/</span> · Palto giyiyorum.</td></tr>
      </table>
      <img class="karakter" src="afis-gorsel/ogrenci-kiz.png" alt="Cevap veren kız öğrenci">
    </div>
  </div>

  <div class="alt-kart">
    <div class="kart-hap hap-pembe"><span class="hap-ikon" style="color:#be185d"><img src="afis-gorsel/ikon-kupa.png" alt="Kupa simgesi"></span>Mini-défis · Kendini Dene</div>
    <div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 1 :</b> Il fait chaud, <span class="bos"></span> je bois de l'eau. <span class="ok">/… jö bua dö lo/</span></div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 2 :</b> Je reste au lit <span class="bos"></span> je suis malade. <span class="ok">/… jö süi malad/</span></div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 3 :</b> Je mets un manteau <span class="bos"></span> il neige. <span class="ok">/… il nej/</span></div>
    </div>
    <div class="cvp"><b>Cevap anahtarı:</b> 1. <b>donc / alors</b> · 2. <b>parce que</b> · 3. <b>parce qu'</b></div>
  </div>

  <div class="alt-kart">
    <div class="kart-hap hap-yesil"><span class="hap-ikon" style="color:#15803d">🚀</span>Modèles de phrases (A1)</div>
    <ul class="madde-liste">
      <li><span class="tik">✓</span><span><span class="k">Je</span> <span class="f">mange</span> <span class="pq">parce que</span> <span class="g">j'ai faim</span>. <span class="ok">/jö manj pars kö je fen/</span></span></li>
      <li><span class="tik">✓</span><span><span class="k">J'</span><span class="f">étudie</span> <span class="pq">parce que</span> <span class="g">j'ai un examen</span>. <span class="ok">/jetüdi pars kö je ön egzamen/</span></span></li>
      <li><span class="tik">✓</span><span><span class="g">Il fait beau</span>, <span class="al">alors</span> <span class="k">je</span> <span class="f">fais</span> du vélo. <span class="ok">/il fe bo alor jö fe dü velo/</span></span></li>
      <li><span class="tik">✓</span><span><span class="g">Pas de bus</span>, <span class="dc">donc</span> <span class="k">je</span> <span class="f">marche</span> ! <span class="ok">/pa dö büs donk jö marş/</span></span></li>
    </ul>
  </div>
</div>

</div>
