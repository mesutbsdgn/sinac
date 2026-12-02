---
baslik: "Mon Bulletin Météo ! — İllüstrasyonlu Sözlü Etkinlik ve Harita Afişi (Activité orale XL)"
tur: "pano"
seviye: "A1 — başlangıç"
yon: yatay
sayfa_tavan: 1
hedef: "DELF-A1 sözlü sunum · Fransa haritası üzerinde hava durumu, mevsimler, zaman bağlaçları ve giysi önerisi sunma"
denetim: "2026-12-02 gemini-4-carbon"
---

<!-- Kaynak: Arketip 3B — İllüstrasyonlu tematik sahne/harita afişi (Activité orale XL · Mon Bulletin Météo). Sunucu, Fransa kabartma haritası ve hava/yayın ikonları metinsiz 2B illüstrasyon; tüm şehir etiketleri, sıcaklıklar, konuşma metni ve 6 adımlı bülten iskeleti keskin vektörel HTML/CSS katmanıdır. ✍️ = A1 kelimeleriyle kurulan örnek sunum cümleleri. -->

<style>
@page { size: 297mm 210mm; margin: 0 !important; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body {
  margin: 0 !important; padding: 0 !important; border: none !important;
  width: 297mm; height: 210mm; overflow: hidden;
  font-family: "Trebuchet MS", "Avenir Next", "Nunito", "Helvetica Neue", Arial, sans-serif;
  font-size: 9.8pt; color: #16283a; line-height: 1.15;
}
.ustbilgi { display: none !important; }

.afis-tuval {
  position: relative; width: 297mm; height: 210mm;
  background: #dff3ff url("afis-gorsel/arka-plan.jpg") center center / cover no-repeat;
  padding: 2.5mm 3.8mm 2.5mm 3.8mm;
  display: flex; flex-direction: column; justify-content: space-between;
}

/* ── 1. ÜST KEMER: TV Rozeti + 3B Parlak Mavi Kapsül + Mikrofon + Activité Orale Plakası ── */
.kemer {
  position: relative; display: flex; align-items: center; justify-content: center;
  height: 19mm; z-index: 6;
}
.tv-arma {
  position: absolute; left: 26mm; top: -.5mm; transform: rotate(-7deg);
  width: 16mm; height: 15.5mm; display: flex; align-items: center; justify-content: center;
  filter: drop-shadow(0 3px 6px rgba(0,0,0,.35));
}
.tv-arma img { width: 15.5mm; height: 15.5mm; object-fit: contain; }

.baslik-kapsul-sarma {
  position: relative; display: flex; flex-direction: column; align-items: center;
}
.mavi-kapsul {
  background: linear-gradient(180deg, #5cc8ff 0%, #1d74d8 46%, #0b4699 52%, #082f6e 100%);
  border: 2.4pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 4px 12px rgba(5, 29, 77, .48), inset 0 2px 3px rgba(255,255,255,.75);
  padding: 1.1mm 12mm 2.1mm 12mm;
}
.mavi-kapsul h1 {
  margin: 0 !important; padding: 0 !important; border: none !important;
  font-size: 1.56rem !important; font-weight: 900; font-style: italic; letter-spacing: .2px;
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

.sag-yayin-rozet {
  position: absolute; right: 5mm; top: .4mm; display: flex; align-items: center; gap: 1.5mm;
}
.sag-yayin-rozet img { width: 12mm; height: 12mm; object-fit: contain; transform: rotate(-8deg); filter: drop-shadow(0 2px 5px rgba(0,0,0,.35)); }
.oral-plaka {
  transform: rotate(-4deg);
  background: linear-gradient(180deg, #38bdf8 0%, #0b4699 100%);
  border: 2pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 3px 8px rgba(0,0,0,.32);
  padding: .9mm 3.8mm; color: #ffffff; font-weight: 900; font-size: .86rem; line-height: 1.05; text-align: center;
}

/* ── 2. ANA 3 SÜTUNLU GÖVDE ── */
.afis-govde {
  display: grid; grid-template-columns: 52mm 164mm 69.4mm; column-gap: 2mm;
  align-items: start; height: 141.5mm; z-index: 4;
}

.cam-kart {
  position: relative; background: rgba(255, 255, 255, .95);
  border: 2pt solid #ffffff; border-radius: 3.4mm;
  box-shadow: 0 3px 10px rgba(12, 38, 74, .22), 0 0 0 1pt rgba(29, 116, 216, .28);
  padding: 4.5mm 2mm 1.4mm 2mm; margin-top: 2.9mm; margin-bottom: 2mm;
}
.kart-hap {
  position: absolute; top: -3mm; left: 2mm; right: 2mm; height: 6mm;
  border: 1.5pt solid #ffffff; border-radius: 999px;
  box-shadow: 0 2px 5px rgba(0,0,0,.26), inset 0 1.5px 2px rgba(255,255,255,.65);
  display: flex; align-items: center; padding: 0 2.2mm 0 7mm;
  color: #ffffff; font-weight: 900; font-size: .81rem; white-space: nowrap;
}
.hap-mavi { background: linear-gradient(180deg, #38bdf8 0%, #0284c7 52%, #075985 100%); }
.hap-mor { background: linear-gradient(180deg, #c084fc 0%, #7e22ce 52%, #4c1d95 100%); }
.hap-yesil { background: linear-gradient(180deg, #4ade80 0%, #15803d 52%, #14532d 100%); }
.hap-lacivert { background: linear-gradient(180deg, #60a5fa 0%, #1e40af 52%, #172554 100%); }
.hap-pembe { background: linear-gradient(180deg, #f472b6 0%, #be185d 52%, #831843 100%); }
.hap-kehribar { background: linear-gradient(180deg, #fde047 0%, #f59e0b 55%, #b45309 100%); color: #2b1200; }

.hap-ikon {
  position: absolute; left: -.8mm; top: -.8mm; width: 7mm; height: 7mm;
  border-radius: 50%; background: #ffffff; border: 1.5pt solid currentColor;
  box-shadow: 0 1.5px 4px rgba(0,0,0,.28);
  display: flex; align-items: center; justify-content: center; font-size: .84rem;
}
.hap-ikon img { width: 5.2mm; height: 5.2mm; object-fit: contain; }

.madde-liste { list-style: none; margin: 0; padding: 0; }
.madde-liste li { display: flex; align-items: flex-start; gap: 1.1mm; margin: .55mm 0; font-size: .81rem; line-height: 1.16; }
.tik {
  flex: 0 0 3.5mm; width: 3.5mm; height: 3.5mm; border-radius: 50%;
  background: linear-gradient(180deg, #4ade80 0%, #15803d 100%);
  color: #fff; font-size: .62rem; font-weight: 900; display: inline-flex; align-items: center; justify-content: center; margin-top: .2mm;
}
.adim-pembe {
  flex: 0 0 3.8mm; width: 3.8mm; height: 3.8mm; border-radius: 50%;
  background: linear-gradient(180deg, #e879f9 0%, #9333ea 100%);
  color: #fff; font-size: .68rem; font-weight: 900; display: inline-flex; align-items: center; justify-content: center;
}

.ok { color: #475569; font-size: .79rem; font-weight: 600; }
.vurgu-mor { background: #e9d5ff; color: #581c87; font-weight: 900; padding: 0 1mm; border-radius: .8mm; }
.vurgu-sari { background: #fef08a; color: #713f12; font-weight: 900; padding: 0 1mm; border-radius: .8mm; }

/* ── 3A. MERKEZ ÜST: CANLI TV HAVA DURUMU STÜDYOSU VE FRANSA HARİTASI (.sahne-ekran) ── */
.sahne-ekran {
  position: relative; width: 164mm; height: 82mm;
  background: radial-gradient(circle at 52% 45%, #7dd3fc 0%, #2563eb 62%, #0f296b 100%);
  border: 2.2pt solid #ffffff; border-radius: 3.8mm;
  box-shadow: 0 4px 12px rgba(8, 30, 74, .34), inset 0 0 0 1.2pt #38bdf8;
  overflow: hidden; display: grid; grid-template-columns: 39mm 89mm 35mm; align-items: stretch;
}
.studyo-logo {
  position: absolute; left: 2.2mm; top: 1.8mm; z-index: 5; transform: rotate(-3deg);
  background: linear-gradient(180deg, #1e40af 0%, #0f172a 100%);
  border: 1.5pt solid #ffffff; border-radius: 2.2mm;
  padding: .7mm 2.4mm; color: #fff; font-weight: 900; font-size: .82rem; line-height: 1.05;
  display: flex; align-items: center; gap: 1mm; box-shadow: 0 2px 6px rgba(0,0,0,.35);
}
.studyo-logo img { width: 5.8mm; height: 5.8mm; object-fit: contain; }
.canli-etiket {
  position: absolute; left: 31.5mm; top: 2.2mm; z-index: 5;
  background: linear-gradient(180deg, #ef4444 0%, #b91c1c 100%);
  border: 1.2pt solid #ffffff; border-radius: 999px;
  padding: .25mm 2.2mm; color: #fff; font-weight: 900; font-size: .74rem;
  box-shadow: 0 2px 4px rgba(0,0,0,.3);
}
.sunucu-kutu {
  position: relative; display: flex; align-items: flex-end; justify-content: center; padding-top: 10mm;
}
.sunucu-kutu img {
  width: 38mm; height: 71mm; object-fit: contain; object-position: bottom center;
  filter: drop-shadow(2px 2px 5px rgba(0,0,0,.35));
}

.harita-kutu { position: relative; width: 89mm; height: 82mm; }
.harita-kutu img.harita-zemin {
  position: absolute; left: 5mm; top: 2mm; width: 78mm; height: 78mm; object-fit: contain;
  filter: drop-shadow(0 3px 7px rgba(4, 20, 56, .45));
}
.sehir-etiket {
  position: absolute; z-index: 4;
  background: rgba(255, 255, 255, .96); border: 1.1pt solid #0284c7; border-radius: 2mm;
  box-shadow: 0 1.5px 4px rgba(0,0,0,.28);
  padding: .25mm 1.2mm; display: inline-flex; align-items: center; gap: .7mm;
  font-size: .76rem; font-weight: 900; color: #0f172a; line-height: 1.04; white-space: nowrap;
}
.sehir-etiket img { width: 4.6mm; height: 4.6mm; object-fit: contain; }
.sehir-etiket b { color: #b91c1c; }

.tahmin-kart {
  margin: 2.2mm 2.2mm 2.2mm 0; background: rgba(255, 255, 255, .96);
  border: 1.6pt solid #ffffff; border-radius: 2.8mm;
  box-shadow: 0 3px 8px rgba(0,0,0,.28); overflow: hidden;
  display: flex; flex-direction: column; justify-content: space-between;
}
.tahmin-baslik {
  background: linear-gradient(180deg, #ef4444 0%, #991b1b 100%);
  color: #ffffff; font-weight: 900; font-size: .78rem; text-align: center; padding: .9mm 1mm; line-height: 1.08;
}
.tahmin-gun {
  padding: .8mm 1.3mm; border-bottom: .5pt solid #e2e8f0; text-align: center; font-size: .77rem; line-height: 1.12;
}
.tahmin-gun:last-child { border-bottom: none; }
.tahmin-derece {
  display: flex; align-items: center; justify-content: center; gap: 1mm; font-weight: 900; color: #0f3d56; font-size: .82rem;
}
.tahmin-derece img { width: 5.2mm; height: 5.2mm; object-fit: contain; }

/* ── 3B. MERKEZ ALT: ÇÖZÜLMÜŞ ÖRNEK BÜLTEN + ATAŞLI SARI KONUŞMA PLANI (.ornek-bulten-kart) ── */
.ornek-bulten-kart {
  position: relative; background: rgba(255, 255, 255, .96);
  border: 2pt solid #ffffff; border-radius: 3.4mm;
  box-shadow: 0 3px 10px rgba(12, 38, 74, .22);
  margin-top: 4mm; height: 55.2mm; padding: 4.4mm 2mm 1.4mm 2mm;
  display: grid; grid-template-columns: 31mm 86mm 41mm; column-gap: 1.8mm; align-items: center;
}
.bugun-vinyet {
  position: relative; height: 47mm; border-radius: 2.4mm; overflow: hidden;
  border: 1.4pt solid #bae6fd; box-shadow: 0 2px 5px rgba(0,0,0,.18);
}
.bugun-vinyet img { width: 100%; height: 100%; object-fit: cover; display: block; }
.bugun-etiket {
  position: absolute; left: 1.5mm; right: 1.5mm; bottom: 1.8mm;
  background: linear-gradient(180deg, #1d74d8 0%, #082f6e 100%);
  border: 1.2pt solid #fff; border-radius: 999px;
  color: #fff; font-weight: 900; font-size: .78rem; text-align: center; padding: .35mm 1mm;
}
.ornek-bulten { font-size: .8rem; line-height: 1.18; color: #0f2942; }
.ornek-bulten p { margin: .45mm 0; }

.yapi-notu {
  position: relative; transform: rotate(-1.5deg);
  background: linear-gradient(180deg, #fef9c3 0%, #fde68a 100%);
  border: 1.4pt solid #d97706; border-radius: 2.2mm;
  box-shadow: 0 3px 7px rgba(0,0,0,.22); padding: 1.6mm 1.8mm 1.2mm 1.8mm;
}
.atas {
  position: absolute; top: -2.4mm; left: 50%; transform: translateX(-50%);
  width: 6mm; height: 3.4mm; border-radius: 1mm; background: #334155; border: 1pt solid #fff;
}
.yapi-baslik {
  text-align: center; font-weight: 900; color: #9a3412; font-size: .79rem;
  border-bottom: .7pt dashed #d97706; padding-bottom: .4mm; margin-bottom: .6mm;
}
.yapi-satir { display: flex; align-items: center; gap: 1mm; font-size: .76rem; margin: .38mm 0; line-height: 1.08; }
.yapi-no {
  flex: 0 0 3.6mm; width: 3.6mm; height: 3.6mm; border-radius: 50%;
  background: #dc2626; color: #fff; font-weight: 900; font-size: .66rem;
  display: inline-flex; align-items: center; justify-content: center;
}

/* ── 4. SAĞ SÜTUN: SÖZLÜK (İKİ BÖLMELİ) + ZAMAN BAĞLAÇLARI + ÖNERİLER ── */
.sozluk-iki { display: grid; grid-template-columns: 52% 46%; column-gap: 2%; align-items: start; }
.alt-hap {
  border-radius: 999px; color: #fff; font-weight: 900; font-size: .76rem;
  padding: .25mm 1.8mm; margin: .3mm 0 .35mm; text-align: center;
}
.ah-mavi { background: linear-gradient(180deg, #29b6f6 0%, #0277bd 100%); }
.ah-pembe { background: linear-gradient(180deg, #ec407a 0%, #ad1457 100%); }
.ah-yesil { background: linear-gradient(180deg, #66bb6a 0%, #2e7d32 100%); }

table.kw { width: 100%; table-layout: fixed; border-collapse: collapse; margin: 0 !important; font-size: .76rem !important; }
table.kw th { display: none; }
table.kw td {
  padding: .2mm .3mm !important; border-bottom: .3pt solid #e2e8f0; vertical-align: middle;
  overflow-wrap: normal; word-break: normal; hyphens: none; text-indent: 0 !important; line-height: 1.08;
}
table.kw td.ik { width: 4.5mm; padding: 0 !important; }
table.kw td.ik img { width: 4mm; height: 4mm; object-fit: contain; display: block; }
table.kw td.f2 { font-weight: 800; color: #0f3d56; }

.baglac-satir { display: flex; align-items: baseline; gap: 1mm; margin: .45mm 0; font-size: .77rem; line-height: 1.12; }
.bag-rozet {
  flex: 0 0 14mm; text-align: center; background: #6d28d9; color: #fff;
  font-weight: 900; font-size: .72rem; border-radius: 999px; padding: .15mm 1mm;
}

/* ── 5. ALT ŞERİT (Sol alt çanta/pusula illüstrasyonunu açık bırakır) ── */
.alt-serit {
  margin-left: 46mm; height: 39.2mm; z-index: 5;
  display: grid; grid-template-columns: 76mm 86mm 77.4mm; column-gap: 2mm; align-items: stretch;
}
.alt-kart {
  position: relative; background: rgba(255, 255, 255, .96);
  border: 2pt solid #ffffff; border-radius: 3.4mm;
  box-shadow: 0 3px 10px rgba(0,0,0,.25);
  padding: 4.4mm 1.8mm 1.2mm 1.8mm; margin-top: 2.7mm;
  display: flex; flex-direction: column; justify-content: space-between;
}
.defi-satir { font-size: .78rem; margin: .28mm 0; line-height: 1.13; }
.kutu-tik {
  display: inline-block; width: 2.8mm; height: 2.8mm; border: 1pt solid #be185d;
  border-radius: .6mm; background: #fdf2f8; vertical-align: -1px; margin-right: .7mm;
}
.bos { display: inline-block; width: 12mm; border-bottom: 1pt solid #be185d; height: .88em; vertical-align: bottom; }
.cvp {
  font-size: .75rem; color: #334155; background: #fdf2f8; border-radius: 1.2mm;
  padding: .3mm 1mm; border-top: .8pt dashed #f472b6;
}
</style>

<div class="afis-tuval">

<div class="kemer">
  <div class="tv-arma"><img src="afis-gorsel/ikon-tv.png" alt="Televizyon bülteni simgesi"></div>
  <div class="baslik-kapsul-sarma">
    <div class="mavi-kapsul"><h1>1. Mon Bulletin <span class="sari">Météo !</span></h1></div>
    <div class="kirmizi-serit">Şekil 1 · Fransa hava durumu haritası, mevsimler, zaman bağlaçları ve öneriler (DELF A1)</div>
  </div>
  <div class="sag-yayin-rozet">
    <img src="afis-gorsel/ikon-mikrofon.png" alt="Stüdyo mikrofonu simgesi">
    <div class="oral-plaka">Activité orale<br><small>30–45 sn</small></div>
  </div>
</div>

<div class="afis-govde">

  <div>
    <div class="cam-kart">
      <div class="kart-hap hap-mavi"><span class="hap-ikon" style="color:#0284c7">🎯</span>Objectifs · Amaç</div>
      <ul class="madde-liste">
        <li><span class="tik">✓</span><span>Bugünün ve yarının havasını sunma: <b>Il fait beau</b> <span class="ok">/il fe bo/</span>.</span></li>
        <li><span class="tik">✓</span><span>Mevsim ve giysi kelimelerini seçme: <b>en hiver</b> <span class="ok">/an iver/</span> (kışın).</span></li>
        <li><span class="tik">✓</span><span><b>quand · lorsque · dès que</b> ile zaman bağlama.</span></li>
        <li><span class="tik">✓</span><span><b>Il faut · Tu dois</b> ile giysi önerisi verme.</span></li>
      </ul>
    </div>

    <div class="cam-kart">
      <div class="kart-hap hap-mor"><span class="hap-ikon" style="color:#7e22ce">👥</span>Déroulement · Adımlar</div>
      <ul class="madde-liste">
        <li><span class="adim-pembe">1</span><span>Haritadan 2 bölge veya şehir seç (<b>Paris, Nice…</b>).</span></li>
        <li><span class="adim-pembe">2</span><span>Bugünkü dereceye ve <b>3 günlük</b> tahmine bak.</span></li>
        <li><span class="adim-pembe">3</span><span>Sarı nottaki <b>6 adımla</b> bültenini kur (30–45 sn).</span></li>
        <li><span class="adim-pembe">4</span><span>Sunucu gibi sınıfa sun: <b>Bonjour à tous !</b> <span class="ok">/bonjur a tus/</span></span></li>
        <li><span class="adim-pembe">5</span><span>Arkadaşların 1 soru sorup 1 giysi önerisi eklesin!</span></li>
      </ul>
    </div>
  </div>

  <div>
    <div class="sahne-ekran">
      <div class="studyo-logo"><img src="afis-gorsel/ikon-parcali.png" alt="Güneş ve bulut"><span>Bulletin<br>Météo</span></div>
      <div class="canli-etiket">● En direct <span style="font-weight:600">/an direkt/</span></div>

      <div class="sunucu-kutu">
        <img src="afis-gorsel/sunucu-kadin.png" alt="Hava durumu sunucusu">
      </div>

      <div class="harita-kutu">
        <img class="harita-zemin" src="afis-gorsel/fransa-harita.png" alt="Fransa fiziki haritası">
        <div class="sehir-etiket" style="top:5%; left:44%"><img src="afis-gorsel/ikon-parcali.png" alt="Parçalı bulutlu"><span>Lille <b>6 °C</b></span></div>
        <div class="sehir-etiket" style="top:24%; left:6%"><img src="afis-gorsel/ikon-semsiye.png" alt="Yağmurlu"><span>Rennes <b>10 °C</b></span></div>
        <div class="sehir-etiket" style="top:23%; left:40%"><img src="afis-gorsel/ikon-parcali.png" alt="Bulutlu"><span>Paris <b>8 °C</b></span></div>
        <div class="sehir-etiket" style="top:20%; left:65%"><img src="afis-gorsel/ikon-kis.png" alt="Karlı"><span>Strasbourg <b>4 °C</b></span></div>
        <div class="sehir-etiket" style="top:42%; left:10%"><img src="afis-gorsel/ikon-ruzgar.png" alt="Rüzgârlı"><span>Nantes <b>12 °C</b></span></div>
        <div class="sehir-etiket" style="top:50%; left:52%"><img src="afis-gorsel/ikon-parcali.png" alt="Serin"><span>Lyon <b>7 °C</b></span></div>
        <div class="sehir-etiket" style="top:60%; left:11%"><img src="afis-gorsel/ikon-gunes.png" alt="Güneşli"><span>Bordeaux <b>14 °C</b></span></div>
        <div class="sehir-etiket" style="top:77%; left:18%"><img src="afis-gorsel/ikon-parcali.png" alt="Ilık parçalı bulutlu"><span>Toulouse <b>13 °C</b></span></div>
        <div class="sehir-etiket" style="top:78%; left:47%"><img src="afis-gorsel/ikon-gunes.png" alt="Açık güneşli"><span>Marseille <b>16 °C</b></span></div>
        <div class="sehir-etiket" style="top:66%; left:67%"><img src="afis-gorsel/ikon-gunes.png" alt="Güneşli"><span>Nice <b>17 °C</b></span></div>
      </div>

      <div class="tahmin-kart">
        <div class="tahmin-baslik">Prévisions · Tahmin<br><small>(3 jours /trua jur/)</small></div>
        <div class="tahmin-gun"><b>Demain</b> <span class="ok">/dömen/</span> (yarın)<div class="tahmin-derece"><img src="afis-gorsel/ikon-semsiye.png" alt="Yağmur"><span>8 °C / 14 °C</span></div></div>
        <div class="tahmin-gun"><b>Après-demain</b> <span class="ok">/apre dömen/</span><div class="tahmin-derece"><img src="afis-gorsel/ikon-gunes.png" alt="Güneş"><span>10 °C / 17 °C</span></div></div>
        <div class="tahmin-gun"><b>Dans 3 jours</b> <span class="ok">/dan trua jur/</span><div class="tahmin-derece"><img src="afis-gorsel/ikon-parcali.png" alt="Bulut"><span>9 °C / 15 °C</span></div></div>
      </div>
    </div>

    <div class="ornek-bulten-kart">
      <div class="kart-hap hap-lacivert"><span class="hap-ikon" style="color:#1e40af">💬</span>Exemple : Mon bulletin météo (A1) · Çözülmüş Örnek</div>

      <div class="bugun-vinyet">
        <img src="afis-gorsel/manzara-kucuk.jpg" alt="Bugünkü hava manzarası">
        <div class="bugun-etiket">Aujourd'hui <span style="font-weight:400">/ojurdüi/</span></div>
      </div>

      <div class="ornek-bulten">
        <p>✍️ <b>Bonjour à tous ! Voici la météo pour aujourd'hui.</b> <span class="ok">/bonjur a tus · vuasi la meteo pur ojurdüi/</span> (Herkese merhaba! İşte bugünün havası.)</p>
        <p>✍️ <b>À Marseille, il fait beau et 16 degrés. À Paris, il y a du vent (8 °C).</b> <span class="ok">/a marsey il fe bo e sez dögre · a pari il ya dü van/</span></p>
        <p>✍️ <b>À Strasbourg, il neige (4 °C). Demain, il pleut au nord.</b> <span class="ok">/a strazbur il nej · dömen il plö o nor/</span> (Yarın kuzeyde yağmur var.)</p>
        <p>✍️ <span class="vurgu-mor">Lorsqu'</span><b>il fait froid,</b> <span class="vurgu-sari">il faut</span> <b>porter un manteau ! Bonne journée !</b> <span class="ok">/lorskil fe frua il fo porte ön manto · bon jurne/</span></p>
      </div>

      <div class="yapi-notu">
        <div class="atas"></div>
        <div class="yapi-baslik">Structure (30–45 sn)</div>
        <div class="yapi-satir"><span class="yapi-no">1</span><span><b>Salutation</b> <span class="ok">/salütasyon/</span> (Selam)</span></div>
        <div class="yapi-satir"><span class="yapi-no">2</span><span><b>Temps général</b> <span class="ok">/tan jeneral/</span> (Genel)</span></div>
        <div class="yapi-satir"><span class="yapi-no">3</span><span><b>Villes & °C</b> <span class="ok">/vil e dögre/</span> (Şehirler)</span></div>
        <div class="yapi-satir"><span class="yapi-no">4</span><span><b>Demain</b> <span class="ok">/dömen/</span> (Yarın tahmini)</span></div>
        <div class="yapi-satir"><span class="yapi-no">5</span><span><b>Conseil</b> <span class="ok">/konsey/</span> (Giysi önerisi)</span></div>
        <div class="yapi-satir"><span class="yapi-no">6</span><span><b>Conclusion</b> <span class="ok">/konklüzyon/</span> (Veda)</span></div>
      </div>
    </div>
  </div>

  <div>
    <div class="cam-kart">
      <div class="kart-hap hap-lacivert"><span class="hap-ikon" style="color:#1e40af">📖</span>Vocabulaire essentiel · Sözlük</div>
      <div class="sozluk-iki">
        <div>
          <div class="alt-hap ah-mavi">La météo · Hava</div>
          <table class="kw">
            <colgroup><col style="width:14%"><col style="width:86%"></colgroup>
            <tbody>
              <tr><td class="ik"><img src="afis-gorsel/ikon-gunes.png" alt="Güneş"></td><td class="f2">il fait beau <span class="ok">/bo/</span> iyi</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-gunes.png" alt="Sıcak"></td><td class="f2">il fait chaud <span class="ok">/şo/</span> sıcak</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-soguk.png" alt="Soğuk"></td><td class="f2">il fait froid <span class="ok">/frua/</span> soğuk</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-semsiye.png" alt="Yağmur"></td><td class="f2">il pleut <span class="ok">/il plö/</span> yağmur</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-kis.png" alt="Kar"></td><td class="f2">il neige <span class="ok">/il nej/</span> kar</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-ruzgar.png" alt="Rüzgâr"></td><td class="f2">du vent <span class="ok">/dü van/</span> rüzgâr</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-firtina.png" alt="Fırtına"></td><td class="f2">un orage <span class="ok">/oraj/</span> fırtına</td></tr>
            </tbody>
          </table>
        </div>
        <div>
          <div class="alt-hap ah-pembe">Saisons · Mevsim</div>
          <table class="kw">
            <colgroup><col style="width:16%"><col style="width:84%"></colgroup>
            <tbody>
              <tr><td class="ik"><img src="afis-gorsel/ikon-ilkbahar.png" alt="İlkbahar"></td><td class="f2">printemps <span class="ok">/prentan/</span> bahar</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-gunes.png" alt="Yaz"></td><td class="f2">l'été <span class="ok">/lete/</span> yaz</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-sonbahar.png" alt="Sonbahar"></td><td class="f2">l'automne <span class="ok">/loton/</span> güz</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-kis.png" alt="Kış"></td><td class="f2">l'hiver <span class="ok">/liver/</span> kış</td></tr>
            </tbody>
          </table>
          <div class="alt-hap ah-yesil">Vêtements · Giysi</div>
          <table class="kw">
            <colgroup><col style="width:16%"><col style="width:84%"></colgroup>
            <tbody>
              <tr><td class="ik"><img src="afis-gorsel/ikon-manto.png" alt="Palto"></td><td class="f2">manteau <span class="ok">/manto/</span> palto</td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-semsiye.png" alt="Şemsiye"></td><td class="f2">parapluie <span class="ok">/paraplüi/</span></td></tr>
              <tr><td class="ik"><img src="afis-gorsel/ikon-ayakkabi.png" alt="Bot"></td><td class="f2">baskets <span class="ok">/basket/</span> spor</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="cam-kart">
      <div class="kart-hap hap-mor"><span class="hap-ikon" style="color:#7e22ce">🔗</span>Connecteurs · Zaman Bağlaçları</div>
      <div class="baglac-satir"><span class="bag-rozet">Quand</span><span><b>Quand il pleut</b>, je reste ici. <span class="ok">/kan til plö/</span> (Yağmur yağınca…)</span></div>
      <div class="baglac-satir"><span class="bag-rozet">Lorsque</span><span><b>Lorsqu'il neige</b>, je mets un manteau. <span class="ok">/lorskil nej/</span> (-dığında)</span></div>
      <div class="baglac-satir"><span class="bag-rozet">Dès que</span><span><b>Dès qu'il fait beau</b>, je sors ! <span class="ok">/de kil fe bo/</span> (-ir -mez)</span></div>
    </div>

    <div class="cam-kart" style="margin-bottom:0">
      <div class="kart-hap hap-kehribar"><span class="hap-ikon" style="color:#b45309"><img src="afis-gorsel/ikon-megafon.png" alt="Megafon simgesi"></span>Conseils (A1) · Öneriler</div>
      <ul class="madde-liste">
        <li><span class="tik">✓</span><span><b>Il faut porter</b> un manteau. <span class="ok">/il fo porte ön manto/</span> (Gerekir.)</span></li>
        <li><span class="tik">✓</span><span><b>Tu dois prendre</b> un parapluie. <span class="ok">/tü dua prandr…/</span> (Almalısın.)</span></li>
      </ul>
    </div>
  </div>

</div>

<div class="alt-serit">
  <div class="alt-kart">
    <div class="kart-hap hap-mavi"><span class="hap-ikon" style="color:#0284c7">💬</span>Expressions utiles (A1)</div>
    <ul class="madde-liste">
      <li><span class="tik">✓</span><span><b>Voici la météo pour…</b> <span class="ok">/vuasi la meteo pur/</span> (İşte … havası)</span></li>
      <li><span class="tik">✓</span><span><b>Au nord / au sud, il fait…</b> <span class="ok">/o nor · o süd il fe/</span> (Kuzeyde/güneyde…)</span></li>
      <li><span class="tik">✓</span><span><b>Il fait 15 degrés (15 °C).</b> <span class="ok">/il fe kenz dögre/</span> (Hava 15 derece.)</span></li>
      <li><span class="tik">✓</span><span><b>Demain, il pleut.</b> <span class="ok">/dömen il plö/</span> (Yarın yağmur var.)</span></li>
    </ul>
  </div>

  <div class="alt-kart">
    <div class="kart-hap hap-pembe"><span class="hap-ikon" style="color:#be185d"><img src="afis-gorsel/ikon-kupa.png" alt="Kupa simgesi"></span>Mini-défis · Kendini Dene</div>
    <div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 1 :</b> À Nice, il <span class="bos"></span> chaud (17 °C). <span class="ok">/a nis il … şo/</span> (hava sıcak)</div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 2 :</b> <span class="bos"></span> il pleut, prends un parapluie ! <span class="ok">/… il plö/</span> (yağınca)</div>
      <div class="defi-satir"><span class="kutu-tik"></span><b>Défi 3 :</b> En hiver, il <span class="bos"></span> porter un manteau. <span class="ok">/il … porte/</span> (gerekir)</div>
    </div>
    <div class="cvp"><b>Cevap anahtarı:</b> 1. <b>fait</b> (/fe/) · 2. <b>Quand / Lorsqu'</b> · 3. <b>faut</b> (/fo/)</div>
  </div>

  <div class="alt-kart">
    <div class="kart-hap hap-yesil"><span class="hap-ikon" style="color:#15803d">📈</span>Pour aller plus loin · İleri Adım</div>
    <ul class="madde-liste">
      <li><span class="tik">✓</span><span><b>Mevsim ekle:</b> <i>En été, il fait chaud, alors je nage.</i> <span class="ok">/an ete il fe şo alor jö naj/</span> (Yazın sıcak, yüzüyorum.)</span></li>
      <li><span class="tik">✓</span><span><b>İki şehri karşılaştır:</b> <i>À Nice il fait beau, <b>mais</b> à Lille il fait froid.</i> <span class="ok">/… me a lil il fe frua/</span> (ama soğuk.)</span></li>
    </ul>
  </div>
</div>

</div>
