---
baslik: "La journée de Félix — Unité 0 hikâyeli oyun afişi"
tur: "pano"
kip: hikaye-oyunu
turkce: var
seviye: "A1 — başlangıç"
yon: yatay
sayfa_tavan: 1
hedef: "A1 sözlü etkileşim · selamlaşma, tanışma, zevk söyleme, sınıf cümleleri ve günler (Unité 0)"
denetim: "2026-12-03 claude — konu kapsamı yayıncı önizlemesindeki Unité 0 (s. 12–17) ile karşılaştırıldı"
---

<!-- Hikâye oyunu iskeleti (arketip 3C): orta tahta yalnız Fransızca; Türkçe yalnız yan kutularda class="tr" içinde. Görseller metinsizdir. -->

<style>
@page { size: 297mm 210mm; margin: 0 !important; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin:0 !important; padding:0 !important; border:none !important; width:297mm; height:210mm; overflow:hidden;
  font-family:"Avenir Next","Trebuchet MS",Arial,sans-serif; color:#14213d; font-size:9pt; line-height:1.15; }
.ustbilgi { display:none !important; }
p { margin:0; }
.tuval { position:relative; width:297mm; height:210mm; padding:2.5mm 3mm;
  background: linear-gradient(rgba(255,247,226,.30),rgba(255,247,226,.30)), url("hikaye-gorsel/zemin.jpg") center/cover; }
.bas { height:20mm; display:flex; align-items:center; justify-content:center; position:relative; }
.bas h1 { margin:0 !important; padding:1mm 14mm 2mm !important; border:2.4pt solid #ffd166 !important; border-radius:7mm;
  background:linear-gradient(180deg,#22458f,#14213d); color:#fff !important; font-family:"Chalkboard SE","Marker Felt",cursive;
  font-size:27pt !important; line-height:1.1; box-shadow:0 1.4mm 0 #e76f51, 0 2.4mm 5mm rgba(0,0,0,.3); }
.bas h1 em { color:#ffd166; font-style:normal; }
.rozet { position:absolute; top:3mm; padding:1.6mm 3mm; border-radius:3mm; background:#fff; border:2pt solid #e76f51;
  font-weight:800; font-size:10pt; text-align:center; box-shadow:0 1mm 3mm rgba(0,0,0,.2); }
.rozet.l { left:2mm; transform:rotate(-3deg); } .rozet.r { right:2mm; transform:rotate(3deg); }
.govde { display:grid; grid-template-columns:44mm 1fr 44mm; column-gap:2.4mm; height:184.5mm; margin-top:.5mm; }
.yan { display:flex; flex-direction:column; justify-content:space-between; }
.kutu { background:rgba(255,255,255,.96); border-radius:3.4mm; border:1.6pt solid var(--c); padding:0 1.8mm 1.2mm;
  box-shadow:0 1mm 3mm rgba(20,33,61,.22); }
.kutu-bas { margin:0 -1.8mm 1mm; padding:1mm 2mm; border-radius:2.6mm 2.6mm 0 0; background:var(--c); color:#fff; font-weight:900; font-size:10.5pt; }
.kutu p { margin:.55mm 0; font-size:9pt; }
.kutu p b { display:block; }
.kutu .tr { display:block; font-size:9pt; color:#5b6478; font-style:italic; line-height:1.1; }
.kutu .liste { font-weight:700; line-height:1.35; }
.kutu .ikili { display:grid; grid-template-columns:auto auto; justify-content:space-between; column-gap:.6mm; font-size:8.2pt; white-space:nowrap; }
.mavi{--c:#22458f}.mercan{--c:#e0533a}.turkuaz{--c:#0f8b8d}.pembe{--c:#c9356e}.yesil{--c:#2d8a4e}.hardal{--c:#b7791f}.mor{--c:#6d3fb5}
.bos { display:inline-block; width:11mm; border-bottom:1pt solid #6d3fb5; }
.cvp { transform:rotate(180deg); font-size:9pt; color:#5b6478; background:#f1eafc; border-radius:1.5mm; padding:.4mm 1mm; margin-top:.8mm; text-align:center; }
.orta { display:flex; flex-direction:column; justify-content:space-between; }
.sira { display:grid; grid-template-columns:repeat(4,1fr); column-gap:4mm; }
.sira.ters { direction:rtl; } .sira.ters > * { direction:ltr; }
.durak { --c:#e0533a; position:relative; height:55.5mm; background:#fff; border:2.6pt solid var(--c); border-radius:4.5mm;
  box-shadow:0 1.2mm 0 var(--c), 0 2.2mm 4mm rgba(20,33,61,.3); display:flex; flex-direction:column; }
.durak.demander{--c:#0f8b8d}.durak.aimer{--c:#c9356e}.durak.classe{--c:#2d8a4e}.durak.jours{--c:#b7791f}.durak.final{--c:#e09f00}
.resim { position:relative; height:36mm; border-radius:3.4mm 3.4mm 0 0; }
.resim img { width:100%; height:100%; object-fit:cover; object-position:50% 35%; border-radius:3.4mm 3.4mm 0 0; display:block; }
.no { position:absolute; left:-2.2mm; top:-2.2mm; width:9.5mm; height:9.5mm; border-radius:50%; background:var(--c); color:#fff;
  border:2pt solid #fff; font-weight:900; font-size:13pt; display:flex; align-items:center; justify-content:center; box-shadow:0 .8mm 2mm rgba(0,0,0,.35); }
.ikon { position:absolute; right:1mm; bottom:-4mm; width:9.5mm; height:9.5mm; border-radius:50%; background:#fff; border:2pt solid var(--c);
  font-size:13pt; display:flex; align-items:center; justify-content:center; }
.etiket { position:absolute; right:-1.6mm; top:-2mm; background:#ffd166; border:1.4pt solid #14213d; border-radius:5mm; padding:.3mm 2mm; font-weight:900; font-size:8.6pt; transform:rotate(3deg); }
.yazi { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:.6mm .8mm; }
.yazi b { font-family:"Chalkboard SE","Marker Felt",cursive; font-size:12.5pt; color:var(--c); line-height:1.1; }
.yazi span { font-size:10.5pt; font-weight:600; line-height:1.15; margin-top:.8mm; }
.ok-ara { position:absolute; z-index:5; width:6.6mm; height:6.6mm; border-radius:50%; background:#ffd166; border:1.4pt solid #14213d;
  display:flex; align-items:center; justify-content:center; font-size:8pt; font-weight:900; }
.ok-ara.sag { right:-6mm; top:15mm; } .ok-ara.sol { left:-6mm; top:15mm; } .ok-ara.asagi { left:calc(50% - 3.3mm); bottom:-6.2mm; }
.final .yazi { background:linear-gradient(180deg,#fff7d6,#ffd966); border-radius:0 0 3.4mm 3.4mm; }
.skor { display:grid; grid-template-columns:repeat(4,1fr); column-gap:2mm; }
.oyuncu { background:#fff; border:1.4pt solid #22458f; border-radius:3mm; padding:.4mm 2mm; font-weight:800; font-size:9pt; text-align:center; }
.yildiz { display:block; color:#e09f00; font-size:11pt; letter-spacing:.3mm; line-height:1.05; }
.piyon { display:inline-block; width:3mm; height:3mm; border-radius:50%; margin-right:1.2mm; }
.p1{background:#e0533a}.p2{background:#0f8b8d}.p3{background:#6d3fb5}.p4{background:#2d8a4e}
</style>

<div class="tuval">
<div class="bas"><div class="rozet l">Unité 0<br>Bienvenue !</div><h1>La journée de <em>Félix</em></h1><div class="rozet r">2 à 4 joueurs<br>1 dé · des pions</div></div>
<div class="govde">
<div class="yan sol-yan"><div class="kutu mavi"><div class="kutu-bas">🎲 Comment jouer ?</div><p><b>① Lance le dé et avance.</b><span class="tr">Zarı at, ilerle.</span></p><p><b>② Fais la mission.</b><span class="tr">Karedeki görevi yap.</span></p><p><b>③ Réussi = 1 étoile ⭐</b><span class="tr">Başarırsan 1 yıldız.</span></p><p><b>④ À la fin, compte tes étoiles !</b><span class="tr">Sonda yıldızlarını say: en çok olan kazanır.</span></p></div><div class="kutu mercan"><div class="kutu-bas">💬 Parler</div><p><b>Bonjour ! Bonsoir ! Salut !</b><span class="tr">Merhaba! İyi akşamlar! Selam!</span></p><p><b>Je m’appelle…</b><span class="tr">Benim adım…</span></p><p><b>Excusez-moi, je suis en retard.</b><span class="tr">Affedersiniz, geç kaldım.</span></p><p><b>Au revoir ! À bientôt !</b><span class="tr">Hoşça kal! Görüşürüz!</span></p></div><div class="kutu turkuaz"><div class="kutu-bas">❓ Demander</div><p><b>Tu t’appelles comment ?</b><span class="tr">(arkadaşa) Adın ne?</span></p><p><b>Vous vous appelez comment ?</b><span class="tr">(resmî) Adınız ne?</span></p><p><b>Tu aimes la mer ?</b><span class="tr">Denizi sever misin?</span></p></div></div>
<div class="orta">
<div class="sira"><div class="durak parler"><div class="resim"><img src="hikaye-gorsel/s01.jpg" alt="Félix : Dis bonjour !"><span class="no">1</span><span class="ikon">💬</span></div><div class="yazi"><b>Dis bonjour !</b><span>Salue le matin,<br>puis le soir.</span></div><span class="ok-ara sag">▶</span></div><div class="durak parler"><div class="resim"><img src="hikaye-gorsel/s02.jpg" alt="Félix : Présente-toi !"><span class="no">2</span><span class="ikon">💬</span></div><div class="yazi"><b>Présente-toi !</b><span>Dis ton prénom.</span></div><span class="ok-ara sag">▶</span></div><div class="durak demander"><div class="resim"><img src="hikaye-gorsel/s03.jpg" alt="Félix : Quel prénom ?"><span class="no">3</span><span class="ikon">❓</span><span class="etiket">🚀 Rejoue !</span></div><div class="yazi"><b>Quel prénom ?</b><span>Demande à un ami,<br>puis au professeur.</span></div><span class="ok-ara sag">▶</span></div><div class="durak aimer"><div class="resim"><img src="hikaye-gorsel/s04.jpg" alt="Félix : J’adore !"><span class="no">4</span><span class="ikon">❤️</span></div><div class="yazi"><b>J’adore !</b><span>Dis deux choses<br>que tu aimes.</span></div><span class="ok-ara asagi">▼</span></div></div>
<div class="sira ters"><div class="durak aimer"><div class="resim"><img src="hikaye-gorsel/s05.jpg" alt="Félix : Beurk !"><span class="no">5</span><span class="ikon">❤️</span></div><div class="yazi"><b>Beurk !</b><span>Dis une chose<br>que tu n’aimes pas.</span></div><span class="ok-ara sol">◀</span></div><div class="durak demander"><div class="resim"><img src="hikaye-gorsel/s06.jpg" alt="Félix : Mer ou montagne ?"><span class="no">6</span><span class="ikon">❓</span></div><div class="yazi"><b>Mer ou montagne ?</b><span>Pose la question<br>à ton voisin.</span></div><span class="ok-ara sol">◀</span></div><div class="durak classe"><div class="resim"><img src="hikaye-gorsel/s07.jpg" alt="Félix : Oh là là !"><span class="no">7</span><span class="ikon">✋</span><span class="etiket">🐢 Raté ? Passe un tour</span></div><div class="yazi"><b>Oh là là !</b><span>Tu ne comprends pas.<br>Demande de répéter.</span></div><span class="ok-ara sol">◀</span></div><div class="durak classe"><div class="resim"><img src="hikaye-gorsel/s08.jpg" alt="Félix : Comment dit-on ?"><span class="no">8</span><span class="ikon">✋</span></div><div class="yazi"><b>Comment dit-on ?</b><span>Demande un mot<br>en français.</span></div><span class="ok-ara asagi">▼</span></div></div>
<div class="sira"><div class="durak classe"><div class="resim"><img src="hikaye-gorsel/s09.jpg" alt="Félix : Mime !"><span class="no">9</span><span class="ikon">✋</span></div><div class="yazi"><b>Mime !</b><span>Mime une consigne.<br>Les autres devinent.</span></div><span class="ok-ara sag">▶</span></div><div class="durak parler"><div class="resim"><img src="hikaye-gorsel/s10.jpg" alt="Félix : En retard !"><span class="no">10</span><span class="ikon">💬</span><span class="etiket">⏰ Réussi ? Avance de 1</span></div><div class="yazi"><b>En retard !</b><span>Excuse-toi vite !</span></div><span class="ok-ara sag">▶</span></div><div class="durak jours"><div class="resim"><img src="hikaye-gorsel/s11.jpg" alt="Félix : La semaine"><span class="no">11</span><span class="ikon">📅</span></div><div class="yazi"><b>La semaine</b><span>Dis les sept jours.</span></div><span class="ok-ara sag">▶</span></div><div class="durak final"><div class="resim"><img src="hikaye-gorsel/s12.jpg" alt="Félix : Au revoir !"><span class="no">12</span><span class="ikon">🏆</span></div><div class="yazi"><b>Au revoir !</b><span>Salue, présente-toi,<br>dis un goût, puis au revoir !</span></div></div></div>
<div class="skor"><div class="oyuncu"><span class="piyon p1"></span>Joueur 1<span class="yildiz">☆☆☆☆☆☆☆☆</span></div><div class="oyuncu"><span class="piyon p2"></span>Joueur 2<span class="yildiz">☆☆☆☆☆☆☆☆</span></div><div class="oyuncu"><span class="piyon p3"></span>Joueur 3<span class="yildiz">☆☆☆☆☆☆☆☆</span></div><div class="oyuncu"><span class="piyon p4"></span>Joueur 4<span class="yildiz">☆☆☆☆☆☆☆☆</span></div></div>
</div>
<div class="yan sag-yan"><div class="kutu pembe"><div class="kutu-bas">❤️ Les goûts</div><p><b>J’aime le chocolat.</b><span class="tr">Çikolata severim.</span></p><p><b>Je n’aime pas le thé.</b><span class="tr">Çay sevmem.</span></p><p class="liste ikili"><span>🌊 la mer</span><span>⛰️ la montagne</span><span>🏙️ la ville</span><span>🎵 la musique</span><span>⚽ le sport</span><span>☕ le café</span><span>📚 les livres</span><span>🍫 le chocolat</span></p><span class="tr">deniz · dağ · şehir · müzik · spor · kahve · kitaplar · çikolata</span></div><div class="kutu yesil"><div class="kutu-bas">✋ En classe</div><p><b>Vous pouvez répéter ?</b><span class="tr">Tekrar eder misiniz?</span></p><p><b>Je ne comprends pas.</b><span class="tr">Anlamıyorum.</span></p><p><b>Comment on dit… en français ?</b><span class="tr">Fransızca … nasıl denir?</span></p><p><b>Écoutez ! Lisez ! Écrivez !</b><span class="tr">Dinleyin! Okuyun! Yazın!</span></p></div><div class="kutu hardal"><div class="kutu-bas">📅 La semaine</div><p class="liste">lundi · mardi · mercredi · jeudi · vendredi · samedi · dimanche</p><span class="tr">Pazartesiden pazara</span></div><div class="kutu mor"><div class="kutu-bas">🙈 Sans regarder !</div><p>Je <span class="bos"></span> Félix.</p><p>Je <span class="bos"></span> aime <span class="bos"></span> le thé.</p><p>Vous pouvez <span class="bos"></span> ?</p><span class="tr">Kutuları kapat, boşlukları söyle.</span><div class="cvp">m’appelle · n’ … pas · répéter</div></div></div>
</div>
</div>
