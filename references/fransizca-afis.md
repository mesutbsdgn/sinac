# Sınaç — Fransızca Afiş, Pano ve Sınıf Fişi Hazırlama Metodu

Bu belge, örnek sınıf oyun afişlerinden (*Jeu de plateau*: neden-sonuç ve sağlık/öneri afişleri) ve ev tipi Fransızca panolardan çıkarılan **görsel + öğretimsel spesifikasyonu**, hazır iskelet şablonlarını ve kontrol listesini tanımlar. Genel kaynak tarama ve öğrenme ilkeleri `references/fransizca-hazirlik.md`, 8 boyutlu denetim çekirdeği `references/ogretim.md` içindedir.

Amaç: Yeni bir afiş, pano ya da sınıf fişi çalışma kâğıdı istendiğinde deneme-yanılmayı sıfıra indirmek; ajanın ilk turda doğru düzeni, doğru renk kodunu ve eksiksiz konuşma/sınama iskeletini kurmasını sağlamaktır.

---

## 0. Bütün afişlerde öncelikli kurallar (kullanıcı kararı; aşağıdaki eski kurallarla çelişirse bunlar geçerli)

1. **Afiş Fransızcadır.** Okunuş ve Türkçe, kullanıcı açıkça istemedikçe yazılmaz.
2. **Orta oyun alanı yalnız Fransızcadır.** Türkçe yalnız sol ve sağ ipucu kutularında durabilir.
3. **Türkçe tek komutla silinir:** her Türkçe parça `class="tr"` içine yazılır; `--turkce yok` (ya da ön bilgide `turkce: yok`) hepsini kaldırır.
4. **Resim öndedir:** her durakta büyük (kartın yarısından fazlası), duygusu ve hareketi olan, metinsiz bir sahne; emoji ve küçük simge yalnız tür işareti olur.
5. **Tek kahraman, tek hikâye:** bütün sahnelerde aynı karakter ve aynı çizim dili; görsel istemlerine ortak karakter tarifi yazılır.
6. **En çok 12 durak**, her durakta tek ve açık Fransızca görev; görev metni ≥ 10,5 pt.
7. **Her görev türü ayrı renk ve ayrı simge**; her türün örnek cevabı yan kutularda bulunur.
8. **Oyun yalnız zar ve piyonla oynanır:** yön okları, yıldız puan şeridi, en az iki sürpriz kare (tekrar at, ilerle, tur bekle).
9. **Öğretim:** ünitenin her konusu en az bir durakta geçer; kapalı kitap sınaması ve ters yazılmış cevabı bulunur.
10. **Teslimden önce:** sayfa görüntüsü gözle denetlenir (Türkçeli ve Türkçesiz iki sürüm); Fransızca bağımsız okutulur.

Bu kurallar yüzünden Sınaç denetçisinin `dil_okunussuz` uyarısı afişlerde beklenen bir sonuçtur; puan yükseltmek için okunuş eklenmez.

## 1. Üç afiş/pano arketipi — önce hangisi olduğunu seç

| İstek / Girdi | Arketip | Sayfa düzeni ve `tur:` | Hazır şablon |
|---|---|---|---|
| Öğretmenin veya kitabın verdiği resimli **sınıf fişi / oyun afişi** (*Jeu de plateau*, kart, çalışma yaprağı) fotoğrafı ya da PDF'i geldi; öğrenci için açıklamalı ve cevaplı çalışma kâğıdı üretilecek | **Arketip 1 · Sınıf Fişi → Cevaplı Çalışma Rehberi** (`kip: afis-rehber`) | `yon: dikey` · A4 · `tur: rehber` | `assets/fransizca-fis-rehber-sablon.md` |
| Bir dil bilgisi konusu veya ders ünitesi için tek bakışta çalışan **Renkli Pano / Ünite Panosu / Nihai Çalışma Panosu** üretilecek | **Arketip 2 · Konu ve Ünite Panosu** (`kip: pano`) | Tek sayfa / ünite panosu: `yon: yatay` · Nihai akış panosu: `yon: dikey` (2 sütun) · `tur: pano` veya `konu-anlatimi` | `assets/fransizca-pano-sablon.md` |
| Sınıf içi sözlü etkinlik için sıfırdan illüstrasyonlu **Oyun Afişi (*Jeu de plateau XL*)** tasarlanacak | **Arketip 3A · İllüstrasyonlu Sınıf Oyun Afişi** (`kip: oyun-afisi`) | `yon: yatay` · tam sayfa A4 · `tur: pano` · SVG kıvrımlı mavi yılan yol + 20 kare | `assets/fransizca-oyun-afisi-sablon.md` |
| Sınıf içi sözlü sunum için sıfırdan illüstrasyonlu **Tematik Sahne / Harita Afişi (*Activité orale XL* — ör. *Mon Bulletin Météo !*)** tasarlanacak | **Arketip 3B · İllüstrasyonlu Tematik Etkinlik Afişi** (`kip: etkinlik-afisi`) | `yon: yatay` · tam sayfa A4 · `tur: pano` · sunucu + harita/sahne + ataşlı `Structure 1..6` notu | `assets/fransizca-etkinlik-afisi-sablon.md` |

---

## 2. Ev stili çekirdeği — biçim, renk ve tablo mühendisliği

### 2.1 Sayfa ve punto matrisi

| Düzen | `@page` kuralı | Taban yazı boyu | Alt sınır |
|---|---|---|---|
| **Yatay Pano** (`yon: yatay`) | `@page { size: A4 landscape; margin: 7mm 8mm 8mm 8mm !important; }` | `html { font-size: 9.5pt–12pt }` | Hiçbir metin sınıfı `< 0.85rem` (≈ 8,5–9 pt) olamaz |
| **Dikey İki Sütunlu Akış** (`yon: dikey`, `.flow`) | `@page { size: A4 portrait; margin: 6.5mm 8mm 7.5mm 8mm !important; }` | `html { font-size: 10pt }` | Tabloda ≥ 9 pt; `.flow { column-count: 2; column-gap: 5mm; column-rule: .6pt solid #cbd5e1; }` |
| **Sınıf Fişi Rehberi** (`yon: dikey`, ikili kart) | `@page { size: A4 portrait; margin: 8mm 9mm 9mm 9mm !important; }` | `html { font-size: 9.5pt }` | Kart içi ≥ 8,5–9 pt; `table.rol` ≥ 9,4 pt |

Tüm pano ve fiş rehberlerinde sağ kenar not şeridi kapatılır: `body { border-right: none !important; padding-right: 0 !important; margin-right: 0 !important; }` ve `.ustbilgi { display: none; }`.

### 2.2 Anlamsal renk sözlüğü (süs renk yok; her renk tek bir işlev taşır)

WCAG 1.4.1 gereği renk **tek başına** bilgi taşıyamaz; yanında daima başlık, etiket (`KİM`, `HASTALIK`, `Sen`) ya da simge bulunur.

**Renk ve hafıza kuralları (15.12.2026, tam metin okumasıyla düzeltildi; dayanak `references/ogretim.md` «Renk ve hafıza», kanıt `docs/kanitlar.md`):**

1. **Tek kod, her belgede aynı.** KİM `#1d4ed8` mavi · FİİL `#b91c1c` kırmızı · GERİSİ `#15803d` yeşil. Pano, fiş, oyun
   afişi ve konu notu aynı kodu kullanır; şablon başına ayrı palet açılmaz.
2. **Aynı renk sayfada tek anlam.** Kırmızı FİİL ise aynı sayfada dişil ya da tuzak için kullanılmaz; mavi KİM ise eril
   için kullanılmaz. Eril/dişil `le` · `la` yazısıyla (gerekirse simgeyle), tuzak 🪤 simgesi ve kutu kenarıyla verilir.
   Eril mavi / dişil kırmızı kodu yalnız KİM · FİİL · GERİSİ renklerinin hiç geçmediği tabloda kullanılabilir.
3. **Renk tek ipucu değil.** Renkli her öğe etiketle (`KİM`, `le`/`la`), kalınla ya da sütun sırasıyla da ayrılır.
   Kırmızı ile yeşilin açıklık farkı 1,3:1'dir; erkeklerin yaklaşık %8'i bu ikisini karıştırabilir.
4. **Sınama: önce aynı renklerle, son tur renksiz.** Renk öğrenirken ve sınarken aynıysa yardım eder; renkli öğrenip
   renksiz sınanmak en kötü sonucu verdi. Sınav kâğıdı siyah-beyaz olduğu için «Kendini dene»nin son turu renksiz
   yazılır (öneri: kaynak desteği azaltmayı önerir, denememiştir).
5. **Zemin: hafıza için değil, okunaklılık için.** Renkli zeminin hatırlamaya yardım ettiği gösterilmedi (tek deney,
   çekinceli); zararlı olduğu da gösterilmedi. Açık tonlu sütun ya da kutu zemini, başlık ve etiketle birlikte ve yazı
   kontrastı ≥ 4,5:1 kalarak kullanılabilir; koyu ya da doygun geniş zemin kullanılmaz (okunaklılık, baskı).
6. **Vurgu az.** İşaretleme, sayfada az öğe işaretliyse çalışır; her şeyi renklendirmek etkiyi siler.

| Sınıf | Anlamı | Zemin | Yazı / Kenar | Kullanıldığı yer |
|---|---|---|---|---|
| `.k` | **KİM** (özne) | beyaz | `#1d4ed8` (kalın, alt çizgi) | Cümle formülü ve `table.blok` |
| `.f` | **FİİL** (çekimli eylem / lokomotif) | beyaz | `#b91c1c` (kalın, alt çizgi) | Cümle formülü ve `table.blok` |
| `.g` / `.s` | **GERİSİ** (nesne, yer, zaman, vagon fiil) | beyaz | `#15803d` (kalın, alt çizgi) | Cümle formülü ve değişebilen boşluk |
| `.s-sq` | Kural / soru sütunu | — | `border-top: 3pt solid #1d4f91` | `.izgara` sütun başlığı |
| `.s-sk` | Karşılaştırma / ipucu sütunu | — | `border-top: 3pt solid #5a3f8f` | `.izgara` sütun başlığı |
| `.s-ql` | Kullanım / kalıp sütunu | — | `border-top: 3pt solid #2d7a3a` | `.izgara` sütun başlığı |
| `.ornek` | Çözülmüş örnek / uygulama sütunu | `#fdf8f2` | `border-top: 3pt solid #b35f0c` | `.izgara` sağ uygulama sütunu |
| `.m` · `.d` · `.c` | `le` (eril) · `la` (dişil) · `les` (çoğul) şapkası | — | `#1d4f91` · `#a3223f` · `#2d7a3a` | Tanımlık ve sıfat uyumu |
| `.tuzak` | `🪤` Sık yapılan hata / sınav tuzağı | `#fff4e5` | `border-left: 2.5pt solid #b35f0c` | Kuralın hemen altı (`<s>yanlış</s> → doğru`) |
| `.dn` · `.dd` | Sınıf kitabı sesi · DELF sesi rozeti | `#0b63b6` · `#d9480f` | `#ffffff` (`nowrap`) | Dinleme bölümü |

### 2.3 Zorunlu tablo ve dizgi kuralları (sayfa taşmalarını önleyen kurallar)

1. **Kelime içi harf kırma yasak:** Tüm tablo hücrelerinde `overflow-wrap: normal; word-break: normal; hyphens: none;` kullanılır. `overflow-wrap: anywhere` ve `word-break: break-all` kısa hücreleri (`Sen` → `S/e/n`, `Biter` → `Bite/r`) parçaladığı için yasaktır.
2. **Kelime tablosu (`table.kw`) sütun kilidi:** Genişlikler hücre sınıflarında değil `<colgroup>` üzerinde verilir (toplam %100'ü aşmaz):
   - 3 sütun (`Fransızca | Okunuş | Türkçe`): `36% / 30% / 34%`
   - 4 sütun (`★ | Fransızca | Okunuş | Türkçe`): `6% / 34% / 30% / 30%`
   - Örnek cümle sınıfı `.o` için negatif `text-indent` tanımlanmışsa kelime tablosunda sıfırlanır: `table.kw td { width: auto !important; text-indent: 0 !important; }`.
3. **Başlıksız yetim satır yasağı:** 10 satır ve altındaki kısa tablolar dış başlığıyla birlikte `.tablo-blok { break-inside: avoid; }` içine alınır. Sayfa ya da sütun aşabilen uzun tablolarda sütun başlıkları (ve gerekiyorsa tablo adı) `<thead>` içine konur.
4. **Diyalog / rol tablosu (`.dlg`, `table.rol`):** İlk sütun (`Kim` / `Rol`) sabit genişlik ve `white-space: nowrap` alır (`13mm–19mm`); **hiçbir satırda rol hücresi boş bırakılmaz** (`🩺 Doktor`, `🤒 Hasta`, `🙂 Sen`).
5. **HTML içinde Markdown kuralı:** İçinde Markdown başlığı (`## …`), tablosu (`| … |`) veya `**kalın**` bulunan her `<div class="…">` açılışına (üst kapsayıcı `.izgara` dahil!) `markdown="1"` yazılır ve tablonun üstünde/altında boş satır bırakılır. Sayfa kırıcı boş etiketler (`<div class="sayfa2"></div>`, `<div class="rolsayfa"></div>`) içerik sarmalamaz, tek satırda kapatılır. `<i>…</i>` içinde `**` yerine `<b>` kullanılır.

---

## 3. Arketip 1 — Sınıf Fişinden Cevaplı Çalışma Rehberi (`kip: afis-rehber`)

Öğretmenin sınıfta dağıttığı ya da fotoğraftan gelen resimli etkinlik/oyun afişleri (ör. *Mission : Pourquoi ? Alors !*, *Mission Santé ! Je suis malade… Que faire ?*) tek başına öğrenciyi konuşturmaz: üzerinde okunuş, Türkçe karşılık, her karenin tam cevabı ve sınav rolü yoktur; ayrıca yapay zekâ üretimi afişlerde dil bilgisi ve kare numarası hataları sık görülür.

Yeni bir fiş geldiğinde `assets/fransizca-fis-rehber-sablon.md` iskeletiyle şu **7 adımı** sırasıyla uygula:

1. **Görsel kesim ve erişilebilirlik:**
   - Tam tahta görselini başlığın altına (`<img class="tahta" src="…" alt="…">`), her karenin kesimini (`14mm × 18mm`) ilgili kartın sol hücresine koy; tahta görselinin altında `Şekil 1: …` açıklamasını bulundur (Sınaç `alt_metin` ve `sekil_basligi` tam puanı).
2. **Fiş hata denetimi (öğrenciye yanlışı ezberletme):**
   - **Yılan (serpantin) sıra kontrolü:** Kareleri fiziksel akış sırasıyla (1. satır soldan sağa, 2. satır sağdan sola, 3. satır soldan sağa…) tek tek say. Tahtada numara kayması/tekrarı varsa kartlara **gerçek sıra numarasını** ver ve parantezde tahtadakini belirt: `30 (tahtada 25)`.
   - **Fransızca dil bilgisi onarımı:** Fişteki hatalı Fransızcayı kartta düzelt (*«Mets de crème»* → **`Mets de la crème`**; *«J'ai le rhume»* → **`J'ai un rhume`**; eksik iki nokta *«Élève J'ai mal»* → **`Élève : J'ai mal`**) ve HTML yorumunda veya kısa notta kaydet.
   - **Fotoğraf bulanıklığı:** Okunamayan yeri tahmin etme; temiz sayfa varsa oradan doğrula, yoksa `⬜` koyup kullanıcıya sor.
3. **Üst konuşma formülü kutusu (`.kalip`):**
   - Oyunun amacını ve her karede kurulacak konuşmayı numaralı adımlarla kur (ör. **① Sorun** → **② Soru** `Que faire ?` → **③ Öneri + `parce que` + neden**; her adımda *Fransızca* + `/okunuş/` + Türkçe).
4. **Üçlü kart / bağlaç rehberi (`.uc`):**
   - Fişteki kare tiplerini (`HASTALIK` kırmızı `.th` · `ÖNERİ` yeşil `.to` · `GÖREV` mor `.tg`) ya da bağlaçları (`parce que` + neden · `alors` + sonuç · `donc` + sonuç; `il/elle/on` önünde `parce qu'` tuzağı 🪤) yan yana üç kutuda açıkla. Öneri karelerinde *"önce bu öneri hangi soruna uyar onu bul, sonra konuşmayı kur"* bilgisini yaz.
5. **Eksiksiz anahtar kelime ve yapı tabloları (`table.kel` + `.kalip`):**
   - Fişin kenar sütunundaki **tüm kelimeler** (`Fişteki kelime + /okunuş/ | Türkçe | Cümle içinde + /okunuş/ | Türkçe`) + karelerde geçen ek fiil/nesneler + dil bilgisi kalıp kutusu (`J'ai mal à la / au / aux / à l'`, `Emir · Ne … pas · Tu dois · Il faut · Tu peux`).
6. **Kare kare ikili cevap kartları (`.kartlar > .sira > .kart`):**
   - Her satırda 2 kart (`width: 49.2%`, `break-inside: avoid`). Her kartta: kare görseli + numara + tür rozeti + Türkçe ad + `🔑 anahtar kelime /okunuş/` + **Sen / Arkadaşın** tam A1 diyaloğu (`✍️` işaretli, FR + `/okunuş/` + TR).
7. **Son sayfa — Sözlü sınav rol diyaloğu (`table.rol`) + Kapalı kitap «Senin sıran»:**
   - **Rol 1 (Resmî — `vous`):** Sınavda hocanın üstleneceği rol (doktor, görevli, satıcı) ve öğrencinin cevapları.
   - **Rol 2 (Arkadaş — `tu`):** Akranla öneri/neden-sonuç konuşması.
   - **Kendini dene — Senin sıran:** Boşluklu (`<span class="bos"></span>`) 3–5 cümle iskeleti ve hemen altında `.cvp` örnek cevap şeridi.

---

## 4. Arketip 2 ve 3 — Konu/Ünite Panosu ve Sıfırdan Oyun Afişi

### 4.1 Konu ve Ünite Panosu (`assets/fransizca-pano-sablon.md`)

- **Tek sayfa konu panosu (`yon: yatay`):** Üstte `# Başlık` + `.giris` (Türkçeden başlayan 2–3 cümlelik mantık özeti) → `.izgara.iz3` veya `.iz4` sütunları (`① Kural ve gruplar` → `② Nasıl seçerim?` → `③ Tuzaklar ve çekim` → `.ornek` `④ Çözülmüş örnek ve kendini dene` + `.cvp`).
- **Ünite panosu (`yon: yatay`):**
  1. **Kapak (1 sayfa):** Ünite sonunda söylenecek 5 cümle (FR · `/okunuş/` · TR) + 7 adımlı "Önce bu, sonra bu" şeridi.
  2. **Dersler (her ders yeni sayfada: `<div class="sayfa2"></div>`):** **Bir sayfada tek yeni konu**; ders başına **20–30 kelime** kesin sınırı (`table.kw`, "Fransızcayı kapat, Türkçeden söyle"); ders sonunda 5–8 soruluk kendini dene + `.cvp`.
  3. **Tek başına görevler (1 sayfa):** Grup etkinliklerinin bireysel `✍️` yazma ve `🎤` konuşma uyarlaması + örnek cevap.
  4. **DELF çalışması (1–2 sayfa):** 🎧 Dinleme (`.dn`/`.dd` etiketli), 📖 Okuma, ✍️ Yazma (form + ≥ 40–60 kelimelik mesaj + puan listesi), 🎤 Konuşma (3 bölüm); cevaplar arkada `.cvp`.
  5. **Sınav kartı (1 sayfa):** En sık 5–8 tuzak (`<s>yanlış</s> → doğru`).
- **Nihai akış panosu (`yon: dikey`, `.flow` 2 sütun):** Her konu bloğu sabit 5 adımla kurulur: `☐ Kazanım başlığı` → `🔧 Cümle kurma formülü (.k · .f · .g)` → `💡 Bilgi ve 🪤 tuzak` → `＋ olumlu · － olumsuz · ？ soru · ↪ cevap örnekleri` → `table.kw konu kelimeleri`; sonda `A Yazma · B Konuşma · C Dinleme · D Okuma · E Sına`.

### 4.2 Sıfırdan İllüstrasyonlu Sınıf Oyun Afişi (*Jeu de plateau XL* & *Activité orale*)

> **Kesin görsel kural (cansız düz tablo yasağı):** Sınıf oyun afişi (*Jeu de plateau XL* veya *Mon Bulletin Météo* tipi sözlü etkinlik afişi) **beyaz zemin üstüne ince gri çizgili düz HTML tablosu olarak üretilmez**. Öte yandan tüm afişi tek seferde yapay zekâ görsel modeline çizdirmek de Fransızca yazımı bozar (*Misalèe*, *Il fait rembe bien ?*, atlanan `5.` kare, çift `20.` kare). Doğru yöntem **iki katmanlı hibrit üretimdir**:
> 1. **Görsel katman (metinsiz 2B hikâye illüstrasyonu — `assets/afis-gorsel/` veya `image-generator` / `bailian-gen`):** Tam sayfa kenarsız manzara arka planı (`arka-plan.jpg`: üstte gökyüzü/bulut/mevsim ağaçları, sol altta sırt çantası + matara + harita + pusula, ortası açık pastel sis) + `#FFFFFF` zeminli 4×4 ikon sayfasından şeffaf kesilmiş kare ikonları (`ikon-*.png`) + karşılıklı konuşan öğrenci karakterleri (`ogrenci-erkek.png`, `ogrenci-kiz.png`). Görsel üretimine **asla yazı/rakam yazdırılmaz**.
> 2. **Vektör metin + 3B kapsül + SVG yılan yol katmanı (`assets/fransizca-oyun-afisi-sablon.md` → `scripts/fransizca_afis_uret.py`):** Playwright Chromium motoruyla (`@page { size: 297mm 210mm; margin: 0 }`) 3B parlak kapsül başlıklar, gölgeler ve keskin vektörel Fransızca + `/okunuş/` + Türkçe metin katmanı doğrudan aranabilir A4 PDF'e basılır.

Beş bölgeli yatay *Jeu de plateau XL* anatomisi (`assets/fransizca-oyun-afisi-sablon.md`):

1. **Üst Kemer (`.kemer`):** Sol üstte `-4deg` eğimli ahşap/parşömen plaka (`Jeu de plateau · oral – A1`), ortada sol armalı **3B parlak mavi kapsül başlık** (`.mavi-kapsul`, beyaz çerçeve + üst cam yansıması + koyu konturlu beyaz/altın sarısı italik başlık `Mission : … !`), hemen altında **3B kırmızı alt şerit** (`.kirmizi-serit`, `Şekil 1 · …` + hedef yapılar) ve sağ üstte `Activité orale` rozeti.
2. **Sol Yönerge Sütunu (3 parlak kapsül başlıklı `.cam-kart` — sol alt çanta/pusula illüstrasyonunun üstünde biter):**
   - Mavi kapsül (`🎯 Objectifs · Amaç`) + yeşil yuvarlak tikler (`✓`).
   - Mor kapsül (`💬 Questions du prof.`) + mor maddeler.
   - Yeşil kapsül (`⚙️ Déroulement · Oyun`) + yeşil numaralı daireler (`1..4`).
3. **Orta Kıvrımlı Yılan Oyun Yolu (`.tahta-cerceve`, 20–48 kare):**
   - Sol üstte eğimli 3B ahşap **`DÉPART`** tabelası, sağ altta damalı bayraklı **`🏁 ARRIVÉE`** tabelası (1. ve sonuncu karenin numarasını kapatmayacak şekilde dış köşede).
   - Karelerin arkasında her satırın tam ortasından geçen ve sağdan/soldan U-dönüşü yapan **SVG kıvrımlı mavi yol** (`.yilan-yol-svg`: beyaz dış kontur + koyu lacivert kenar + parlak mavi şerit + kesikli orta çizgi).
   - **Yılan numaralama ve CSS kuralı:** Kaynak `.md` içinde tüm kareler doğal sırayla (`1..4`, `5..8`, `9..12`, `13..16`, `17..20`) yazılır; çift satırlara `.yilan-satir.ters` (`flex-direction: row-reverse`) verilir.
   - **Kare içi tasarım:** Sol üstte **3B parlak kırmızı daire numara rozeti** (`.sayi-rozet`), üstte kalın Fransızca + `/okunuş/`, sağ altta **canlı hikâye ikonu** (`.kare-resim`, `12–14mm`), sol altta kısa Türkçe ipucu; özel görev kareleri **altın sarısı gradyan** (`.kare.defi`: `Défi !` / `Mission finale !`) alır.
4. **Sağ Sözlük ve Yapı Sütunu (`📖 Vocabulaire` + `❗ Bağlaç/Yapı`):** Renkli alt kapsüller (`ah-mavi`, `ah-pembe`), her satırın solunda mini ikon bulunan `<table class="kw">` ve altta 3 sütunlu özet şeridi (`.baglac-3`).
5. **Alt Şerit (`.alt-serit`, sol alt çanta/harita/pusula köşesini açık bırakacak şekilde `margin-left: 46mm`):**
   - Solda `💬 Exemple de dialogue`: sol ve sağda erkek/kız öğrenci illüstrasyonu, ortada pembe `A` / sarı `B` rozetli `<table class="dlg">`.
   - Ortada pembe kapsüllü + altın kupalı `🏆 Mini-défis · Kendini Dene` (`☐ Défi 1..3`, `.bos` boşlukları ve `.cvp` cevap anahtarı).
   - Sağda yeşil kapsüllü `🚀 Modèles de phrases (A1)` (KİM–FİİL–GERİSİ renkli model cümleler).
- **Alt tür — *Activité orale / Bulletin Météo* afişi:** Aynı arka plan, üst kemer, sol/sağ/alt parlak kapsül kartlar korunur; orta yılan tahtanın yerine tematik sahne/harita (ör. sunucu + Fransa hava durumu haritası + 3 günlük tahmin kutusu) ve ataşlı sarı not kâğıdı (`Structure 1..6`) yerleşir.

---

### 4.3 Hikâye Oyunu Afişi (`kip: hikaye-oyunu`) — sıfırdan oyun afişinde ilk tercih

Şablon `assets/fransizca-hikaye-oyunu-sablon.md` + `assets/hikaye-gorsel/` (kahraman: Félix tilki, 12 sahne + köy haritası zemini).
Düzen: üstte kurdele başlık; solda ve sağda renkli ipucu kutuları; ortada 3 × 4 yılan yol (büyük sahne, numara, tür simgesi, kısa görev);
altta dört oyuncunun yıldız şeridi. Yeni ünite için yeni sahneler aynı kahraman tarifiyle ve "no text, no letters, no numbers" koşuluyla üretilir. Oyun ve görsel seçimi ile görsel üretimi: `gorsel-ve-oyunlastirma.md`.

```bash
python3 <sinac-koku>/scripts/fransizca_afis_uret.py AFIS.md --cikti AFIS.pdf --png AFIS.png
python3 <sinac-koku>/scripts/fransizca_afis_uret.py AFIS.md --cikti AFIS-FR.pdf --turkce yok
python3 <sinac-koku>/scripts/fransizca_hazirlik.py AFIS.md --pdf AFIS.pdf
```

Ön-kontrol: `fr_hikaye_orta_turkce`, `fr_hikaye_turkce_katman`, `fr_hikaye_okunus`, `fr_hikaye_durak_sayisi`, `fr_hikaye_durak_sira`, `fr_hikaye_gorsel`.

## 5. Afiş ve Fiş Kontrol Listesi (üretim sonunda çalıştır)

```bash
# İllüstrasyonlu afişi tam CSS3 + SVG + arka planla A4 PDF ve PNG'ye bas:
python3 <sinac-koku>/scripts/fransizca_afis_uret.py AFIS.md --cikti AFIS.pdf --png AFIS.png
# Yapısal ön-kontrol ve 8 boyutlu Sınaç ölçümü:
python3 <sinac-koku>/scripts/fransizca_hazirlik.py AFIS.md --kip oyun-afisi --pdf AFIS.pdf
python3 <sinac-koku>/scripts/ogretim_denetim.py AFIS.md --pdf AFIS.pdf --alan dil --dil fr --json
```

- [ ] **Şablon ve tür uyumu:** `tur: pano`, `konu-anlatimi` ya da `rehber` seçildi (`alistirma` kullanılmadı); `yon:` ve `sayfa_tavan:` belirlendi.
- [ ] **Görsel ve şekil erişilebilirliği:** Her `<img>` etiketinde anlamlı `alt="…"` var; 3+ görselli fiş rehberinde `Şekil 1: …` başlığı yer alıyor.
- [ ] **Kare numarası ve kaynak dil onarımı (fiş rehberinde):** Kareler `1..N` eksiksiz ilerliyor; kaynak tahtada baskı kayması varsa `N (tahtada M)` ile eşlendi; kaynak fişteki bozuk Fransızca ifadeler düzeltildi.
- [ ] **Tablo ve sütun güvenliği:** `overflow-wrap: anywhere` yok; `table.kw` genişlikleri `<colgroup>` üzerinde ve `text-indent: 0`; kısa tablolar `break-inside: avoid`, uzun tablolar `<thead>` içinde; diyalogda boş rol hücresi yok.
- [ ] **Renk ve terimsiz anlatım:** KİM (`.k`) · FİİL (`.f`) · GERİSİ (`.g`) tutarlı; dil bilgisi terimi sayısı ≤ 12; öğrenci metninde iç etiket (`Cahier s.`, `Pano 07`, `Leçon 12`) sızıntısı yok.
- [ ] **Üretim + kendini sınama tam:** Afişte okunuş ve Türkçe yalnız kullanıcı istediyse (bkz. §0), çalışma rehberinde her Fransızca ifadenin yanında `/okunuş/` + Türkçe var; sonda rol diyaloğu (`vous`/`tu`) ve boşluklu kapalı kitap sınama (`.bos` + `.cvp`) yer alıyor.
- [ ] **Evrim kuralı:** Kullanıcı yeni bir örnek fiş/pano stili onayladığında yalnız ilgili şablon (`assets/fransizca-*.md`) ve bu listedeki fark güncellenir; denetçi çekirdeğine dokunulmaz.
