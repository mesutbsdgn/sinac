---
baslik: "Etkinlik Adı — Oyun ve Fiş Cevap Rehberi"
tur: "rehber"
seviye: "A1 — başlangıç"
yon: dikey
sayfa_tavan: 6
hedef: "DELF-A1 sözlü üretim · sınıf etkinlik fişindeki karelerle neden-sonuç ve öneri cümlesi kurma"
denetim: "2026-12-01 model-adi"
---

<!-- Kaynak: Sınıf içi sözlü oyun afişi (Jeu de plateau · oral A1). Afişteki kare numarası ve dil bilgisi onarımları kart başlıklarında parantez içinde belirtilmiştir. ✍️ = A1 kelimeleriyle kurulan örnek konuşmalar. -->

<style>
@page { size: A4 portrait; margin: 8mm 9mm 9mm 9mm !important; }
html { font-size: 9.5pt !important; }
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #1e293b; border-right: none !important; padding-right: 0 !important; margin-right: 0 !important; }
.ustbilgi { display: none; }
h1 { font-size: 1.35rem !important; margin: 0 0 1.2mm !important; color: #0f3d56; }
h2 { background: #0f766e; color: #fff !important; padding: 1.1mm 3mm; border-radius: 1.5mm; margin: .7rem 0 .35rem !important; font-size: 1.02rem !important; break-after: avoid; }
.sekil-kutu { text-align: center; margin: .2rem 0 .35rem; break-inside: avoid; }
img.tahta { width: 32%; display: block; margin: 0 auto .15rem; border-radius: 2mm; }
.sekil-alt { font-size: .8rem; color: #475569; margin: 0; }
.kalip { background: #f0fdfa; border-left: 4pt solid #0d9488; padding: 1mm 3mm; font-size: .88rem; margin: .3rem 0 .45rem; line-height: 1.28; break-inside: avoid; }
.uc { display: flex; gap: 2mm; margin: .3rem 0 .45rem; }
.uc div { flex: 1; border-radius: 2mm; padding: 1.2mm 2.4mm; font-size: .85rem; line-height: 1.24; break-inside: avoid; }
.kutu-a { background: #fff7ed; border: 1pt solid #ea580c; }
.kutu-b { background: #f0fdf4; border: 1pt solid #16a34a; }
.kutu-c { background: #eff6ff; border: 1pt solid #2563eb; }
.tur { display: inline-block; border-radius: 1mm; padding: 0 1.2mm; color: #fff; font-size: .72rem; font-weight: 700; margin-right: 1mm; }
.th { background: #b91c1c; } .to { background: #15803d; } .tg { background: #6d28d9; }
.pq { color: #c2410c; font-weight: 700; } .ok { color: #6b7280; }
table.kel { width: 100%; table-layout: fixed; font-size: .84rem; border-collapse: collapse; margin: .2rem 0 .4rem; break-inside: avoid; }
table.kel th, table.kel td { padding: .35mm 1.3mm !important; border-bottom: .4pt solid #e5e7eb; vertical-align: top; overflow-wrap: normal; word-break: normal; hyphens: none; }
table.kel th { background: #0f766e; color: #fff; text-align: left; }
.kartlar { font-size: 0; }
.sira { font-size: 0; break-inside: avoid; }
.kart { display: inline-block; vertical-align: top; width: 49.2%; box-sizing: border-box; margin: 0 .8% 1mm 0; border: .8pt solid #99f6e4; border-radius: 2mm; padding: 1.2mm; break-inside: avoid; font-size: 8.6pt; line-height: 1.22; }
.sira .kart:last-child { margin-right: 0; }
.kart table { width: 100%; border: none !important; margin: 0 !important; border-collapse: collapse; }
.kart td { border: none !important; padding: 0 !important; vertical-align: top; background: none !important; overflow-wrap: normal; word-break: normal; hyphens: none; }
.kart td.r { width: 14mm; padding-right: 2mm !important; }
.kart td.r img { width: 14mm !important; height: 18mm; object-fit: cover; border-radius: 1.2mm; display: block; }
.kart .ust { font-weight: 700; color: #0f766e; font-size: .92rem; margin: 0 0 .2mm; }
.kart .an { color: #92400e; font-size: .8rem; margin: 0 0 .3mm; }
.kart p { margin: .2mm 0; }
.rolsayfa { break-before: page; }
.rolbas { font-weight: 700; color: #0f766e; font-size: .98rem; margin: .35rem 0 .15rem; break-after: avoid; }
table.rol { width: 100%; border-collapse: collapse; font-size: .92rem; line-height: 1.25; margin: 0 0 .4rem !important; break-inside: avoid; }
table.rol td { padding: .6mm 1.4mm !important; border-bottom: .4pt solid #e5e7eb; vertical-align: top; overflow-wrap: normal; word-break: normal; hyphens: none; }
table.rol td.kim { width: 19mm; font-weight: 700; color: #334155; white-space: nowrap; }
table.rol .tr { color: #15803d; }
.bos { display: inline-block; width: 24mm; border-bottom: .8pt solid #6a737b; height: 1em; vertical-align: bottom; }
.cvp { font-size: .86rem; color: #3c4750; border-top: 1pt dashed #b9c3ca; margin-top: 1.6mm; padding-top: 1mm; break-inside: avoid; }
</style>

# 1. Etkinlik Rehberi ve Konuşma İskeleti

<div class="sekil-kutu">
<img class="tahta" src="etkinlik/oyun-tahtasi.jpg" alt="Sınıf oyun tahtası genel görünümü">
<p class="sekil-alt"><b>Şekil 1:</b> Sınıf oyun afişinin genel düzeni ve yılan (serpantin) kare sırası.</p>
</div>

<div class="kalip">
<b>Oyunun amacı:</b> Düştüğün karedeki durumu söylemek ve <b>nedeniyle birlikte</b> öneri vermek. Her konuşma <b>3 adımdır</b>:<br>
<b>① Durum / Sorun</b> → <i>Je suis fatigué.</i> <span class="ok">/jö süi fatige/</span> Yorgunum.<br>
<b>② Soru</b> → <i>Que faire ?</i> <span class="ok">/kö fer/</span> Ne yapmalıyım?<br>
<b>③ Öneri + <span class="pq">parce que</span> + neden</b> → <i>Repose-toi <span class="pq">parce que</span> tu es fatigué.</i> <span class="ok">/röpoz tua pars kö tü e fatige/</span> Dinlen, çünkü yorgunsun.
</div>

<div class="uc">
<div class="kutu-a"><span class="tur th">DURUM</span> <b>Resimli kare</b><br><b>Sen</b> durumu ve soruyu söylersin (① + ②). <b>Arkadaşın</b> öneriyi kurar (③).</div>
<div class="kutu-b"><span class="tur to">ÖNERİ</span> <b>Öneri yazan kare</b><br>Önce bu önerinin <b>kime uyduğunu</b> bul, sonra ① ② ③ konuşmasını tamamla.</div>
<div class="kutu-c"><span class="tur tg">GÖREV</span> <b>Etkileşim karesi</b><br>Soru sor, iki öneri bağla ya da ikili diyalog kur.</div>
</div>

## 2. Fişteki Anahtar Kelimeler ve Kalıplar

<table class="kel">
<colgroup><col style="width:28%"><col style="width:18%"><col style="width:34%"><col style="width:20%"></colgroup>
<thead><tr><th>Fişteki kelime</th><th>Türkçe</th><th>Cümle içinde</th><th>Türkçe</th></tr></thead>
<tbody>
<tr><td><b>la fatigue</b> <span class="ok">/la fatig/</span></td><td>yorgunluk</td><td><b>Je suis fatigué(e).</b> <span class="ok">/jö süi fatige/</span></td><td>Yorgunum.</td></tr>
<tr><td><b>le rhume</b> <span class="ok">/lö rüm/</span></td><td>nezle</td><td><b>J'ai un rhume.</b> <span class="ok">/je ön rüm/</span></td><td>Nezleyim.</td></tr>
</tbody>
</table>

## 3. Kareler ve Çözülmüş Cevaplar

<div class="kartlar">
<div class="sira">
<div class="kart"><table><tr><td class="r"><img src="etkinlik/kare-01.jpg" alt="Kare 1 yorgunluk görseli"></td><td>
<p class="ust"><span class="tur th">DURUM</span>1 · Yorgunluk</p>
<p class="an">🔑 la fatigue <span class="ok">/la fatig/</span></p>
<p>✍️ <b>Sen:</b> Je suis fatigué. Que faire ? <span class="ok">/jö süi fatige · kö fer/</span> Yorgunum. Ne yapmalıyım?</p>
<p>✍️ <b>Arkadaşın:</b> Dors bien <span class="pq">parce que</span> tu es fatigué. <span class="ok">/dor byen pars kö tü e fatige/</span> İyi uyu, çünkü yorgunsun.</p>
</td></tr></table></div>
<div class="kart"><table><tr><td class="r"><img src="etkinlik/kare-02.jpg" alt="Kare 2 dinlenme önerisi görseli"></td><td>
<p class="ust"><span class="tur to">ÖNERİ</span>2 <span class="ok">(tahtada 2)</span> · Repose-toi ! = Dinlen!</p>
<p><i>Kime? Yorgun ya da hasta olana.</i></p>
<p>✍️ <b>Sen:</b> J'ai un rhume. Que faire ? <span class="ok">/je ön rüm · kö fer/</span> Nezleyim. Ne yapmalıyım?</p>
<p>✍️ <b>Arkadaşın:</b> Repose-toi <span class="pq">parce que</span> tu as un rhume. <span class="ok">/röpoz tua pars kö tü a ön rüm/</span> Dinlen, çünkü nezlesin.</p>
</td></tr></table></div>
</div>
</div>

<div class="rolsayfa"></div>

## 4. Sözlü Sınav Rol Diyaloğu ve Kendini Sınama

<p class="rolbas">Rol 1 · Resmî konuşma (hoca görevli/doktor: <i>vous</i>)</p>
<table class="rol">
<tr><td class="kim">🩺 Doktor</td><td><b>Bonjour. Qu'est-ce qui ne va pas ?</b> <span class="ok">/bonjur · keski nö va pa/</span> · <span class="tr">İyi günler. Neyiniz var?</span></td></tr>
<tr><td class="kim">🙂 Sen</td><td><b>Bonjour docteur. J'ai un rhume. Que faire ?</b> <span class="ok">/bonjur doktör · je ön rüm · kö fer/</span> · <span class="tr">Merhaba doktor. Nezleyim. Ne yapmalıyım?</span></td></tr>
<tr><td class="kim">🩺 Doktor</td><td><b>Il faut dormir et boire de l'eau.</b> <span class="ok">/il fo dormir e buar dö lo/</span> · <span class="tr">Uyumak ve su içmek gerekir.</span></td></tr>
</table>

<p class="rolbas">Kendini dene — Senin sıran (bakmadan doldur)</p>
<div class="kalip">
1. <b>Bonjour docteur, je suis <span class="bos"></span>. Que faire ?</b> <span class="ok">/bonjur doktör jö süi … kö fer/</span><br>
2. <b>Il faut dormir <span class="bos"></span> tu es fatigué.</b> <span class="ok">/il fo dormir … tü e fatige/</span>
<div class="cvp"><b>Cevap anahtarı:</b> 1. <b>fatigué / malade</b> (/fatige · malad/) · 2. <b>parce que</b> (/pars kö/)</div>
</div>
