# Sınaç — Fransızca Doküman Hazırlığı Rehberi

Bu rehber, Sınaç'ın denetçi çekirdeğini (`references/ogretim.md` ve `scripts/ogretim_denetim.py`) değiştirmeden yeni bir **Fransızca öğretim belgesi** (günlük çalışma kılavuzu, ünite/konu panosu, kelime listesi, DELF hazırlık kâğıdı, butik e-kitap bölümü ya da sınıf etkinlik/fiş rehberi) üretilirken ajanı yönlendirir.

Amaç, hatayı belge bittikten sonra yakalamak değil; üretimi baştan **kaynak tarama → ilke ve ev stiliyle yazma → otomatik ölçme → düzeltme** döngüsüne oturtmaktır. Afiş, pano ve sınıf oyun fişlerinin görsel/şablon kuralları ayrıca `references/fransizca-afis.md` dosyasındadır.

---

## 1. Kapalı döngü (üretim sırası)

1. **Elde olanı tara (mükerrerlik kapısı):** Aynı konuda üretilmiş ders notu, pano, kelime listesi ya da butik e-kitap bölümü var mı bak. Varsa yeni belge açma, var olanı güncelle ya da ondan beslen.
2. **Kanalı ve belge türünü kilitle:** Belge **ana kanal** (günlük okuma/tanıma kılavuzu) mı, **ikinci kanal** (üretim: konuşma, yazma, DELF, pano, sınıf fişi) mı belirle; iki kanalın kurallarını karıştırma.
3. **Şüpheli kuralı doğrula (son çare web):** Kitaplar çelişiyorsa ya da "her zaman / asla" gibi mutlak bir dil kuralı yazacaksan birincil Fransızca kaynaklardan doğrula ve kaydını tut.
4. **Öğrenme ilkeleri ve ev stiliyle taslağı kur:** Aşağıdaki §4 ve §5 kurallarıyla `.md` taslağını yaz.
5. **Ön-kontrol ve Sınaç denetimi:** Önce `scripts/fransizca_hazirlik.py`, ardından `scripts/ogretim_denetim.py --alan dil --dil fr` çalıştır; ENGEL/HATA sıfırlanmadan ve PDF sayfa görüntüleri gözle denetlenmeden teslim etme.

---

## 2. Adım 1 — Kaynak tarama ve envanter haritası

### 2.0 Kaynak politikası (kullanıcı kitap ya da dergi adı vermese de geçerli)

**Çalışma biçimi: sormadan karar ver, sonra düzeltme al.** Kullanıcıdan kalıp dosyası, kitap seçimi, oyun türü ya da
ara onay isteme. Konuya ve seviyeye göre kaynağı, kalıpları, oyunu ve görseli sen seç; belgeyi bitir, denetimleri
çalıştır, kısa özetle teslim et. Kullanıcı "şu kelime hatalı" dediğinde:

1. Belgeyi düzelt.
2. `fransizca_kaynak.py --duzeltme-ekle "yanlış" "doğru"` ile kaydet (kullanıcıya dosya doldurtma). Yanlışı, tek
   başına başka yerde doğru olabilecek sözcük yerine kısa bağlamıyla yaz (`Je aime`, yalnız `aime` değil).
3. Belgeyi yeniden üret ve denetle. Defter sonraki bütün belgelerde okunur; yinelenen hata bulunursa teslimden önce giderilir.

Yalnız şu durumlarda sor: ücret doğuracak bir sağlayıcı gerekiyorsa, gerçek kişi/öğrenci verisi işlenecekse, yayımlama
ya da gönderme istenecekse.

Kalıp, kural ve örnek şu sırayla alınır; üst basamakta varsa alta inilmez:

| Sıra | Kaynak | Belgede |
|---|---|---|
| 1 | **Verilmiş düzeltmeler** (kendiliğinden tutulan `_SISTEM/hoca-duzeltmeleri.tsv`) ve varsa hocanın mesajda ya da `_SISTEM/hoca-kaliplari.md` dosyasında verdiği kalıplar (**zorunlu değil**) | Önceliklidir. Açık bir hata görülürse doğrusu kullanılır ve teslim özetinde söylenir |
| 2 | **Yerel gramer ve fiil kitapları** (`KITAPLIK/03_GRAMER`, `04_FIIL-CEKIM`) | Kural kaynağı |
| 3 | **Yerel ders kitapları**, sonra alıştırma ve konuşma kitapları (`01`, `02`, `05`) | Kalıp ve örnek kaynağı |
| 4 | **Birincil Fransızca siteler** (§3.2) | Yalnız şüpheli kuralı doğrulamak için; tarih ve URL kaydedilir |
| 5 | **Modelin kendi cümlesi** | `✍️` ile işaretlenir, kullanıcıya ayrıca listelenir; doğrulanamayan bilgi `⬜` |

İngilizce anlatımlı kaynaklar (Collins, Easy French, Conjugation Course) ve kişisel ek notlar yalnız örnek sayılır; ek
notlardan yayımlanacak ürüne metin taşınmaz. Butik derlem (`08`), dizin dosyaları ve yapay zekâ özetleri taranmaz.
Kullanıcı belirli bir kitap adı verirse o kitap öne geçer; kitap kitaplıkta yoksa bu söylenir.

```bash
python3 <sinac-koku>/scripts/fransizca_kaynak.py --konu "<konu>" --proje-kok <fransizca-koku>     # hangi kitap, kaçıncı sayfa
python3 <sinac-koku>/scripts/fransizca_kaynak.py --kalip "Comment on dit … en français" --proje-kok <fransizca-koku>
python3 <sinac-koku>/scripts/fransizca_kaynak.py --belge BELGE.md --rapor BELGE.kaynak.md --proje-kok <fransizca-koku>
```

`--proje-kok` yerine `SINAC_FRANSIZCA_KOK` ya da beceri kökünde depoya girmeyen `yerel-kaynak.json` (`{"kok": "…"}`)
kullanılabilir. Betik kitapları kullanıcının diskinde yerinde okur; kitap metni depoya kopyalanmaz.

**Teslimde zorunlu kaynak özeti:** kaç cümle kitaplıkta geçiyor, hangileri geçmiyor, hangi site açıldı (açılmadıysa
"web kullanılmadı"). Kaynak dökümü ayrı dosyadır; kitap adı ve sayfa öğrenci belgesine yazılmaz. Dökümde "geçiyor"
yalnız o dizilişin bir kitapta bulunduğunu gösterir (tek sözcük ve başlıklarda değeri azdır). Bulunamayan cümle
kendiliğinden ele alınır: aynı anlamda kitapta geçen kalıp varsa o kullanılır; yoksa dil bilgisi yönünden gözden
geçirilip bırakılır (şüpheliyse §3.2 sitelerinden doğrulanır) ve özette sayısı söylenir. Hoca onayı beklenmez.

Sıfırdan metin üretmeden önce çalışma ağacındaki (`<fransizca-koku>/`) mevcut ürünleri tara:

```bash
python3 <sinac-koku>/scripts/fransizca_hazirlik.py --ara "<konu sözcükleri>" --proje-kok <fransizca-koku>
# Proje içindeysen doğrudan:
python3 _SISTEM/cikti-kaydi.py --ara <konu sözcükleri>
```

### 2.1 Proje içi kaynak haritası (okuma önceliğiyle)

| İhtiyaç | Bakılacak yer (`<fransizca-koku>/` altında) | Kural |
|---|---|---|
| Bu konuda üretilmiş belge var mı? | `_SISTEM/CIKTI-KAYDI.md` (`.json`) · `_SISTEM/DERS-NOTLARI-DIZINI.md` | **Yeni belge açma, var olanı güncelle.** PDF okuma; dizinden `.md` satır aralığını oku |
| Konu hangi kitabın kaçıncı sayfasında? | `KONU-INDEKSI.md` · 140 günlük plan `_SISTEM/KONU-AGACI.md` | Sayfa numarasını ezberden yazma; `<!-- sayfa N -->` işaretinden doğrula |
| Ders kitapları ve DELF hazırlık | `KITAPLIK/01_DERS-KITAPLARI/` (*Inspire 1*, *Édito A1 2e éd.*, *Alter Ego*, *Le DELF A1/A2 100 % réussite*, *ABC DELF A1*) | Her klasörde önce `00-INDEKS.md` okunur. Ses dökümleri ve *Corrigés* cevap anahtarıdır; alıştırmanın önüne konmaz |
| Türkçe gramer anlatımı | `KITAPLIK/03_GRAMER/` (Fono Dilbilgisi, Kübra Kutlu, Hakan Gül, 15 Günde A1) | *15 Günde*, *Hakan Gül* ve *Günlük Konuşma* kitaplarının okunuş sütunlarını taşıma. `Edito-A1-Turkce-Ozet.md` AI özetidir, kaynak alınmaz. İngilizce anlatımlı kaynak kullanılmaz |
| Doğrulanmış cümle ve sınav sorusu | `_SISTEM/ciftler.json` (kitap+sayfa künyeli) · `_SISTEM/sinav-sec.py` · `YDS/CIKMIS-SORULAR/` | Örnek önce kaynaklı çiftten/kitaptan gelir; ajanın kurduğu her yeni cümle `✍️` taşır |
| Kelime, anlam ve okunuş | `_SISTEM/kelime-havuzu.json` · `_SISTEM/sozluk-2613.json` · `_SISTEM/pano-kelimeleri-cekirdek-a1.json` · `YDS/kelime-anki.tsv` | Emin olmadığın anlam/okunuşu uydurma; `⬜` bırak |

### 2.2 PDF butik ürünleri (`KITAPLIK/08_SHOPIER-12-KITAP/`) nasıl kullanılır?

Ticari/sosyal medya kaynaklı 12 e-kitaplık derlem (1.352 sayfa; ayrıntılı denetim: `00-INCELEME-VE-KALITE-RAPORU.md`) akademik ders kitaplarıyla (*Édito*, *Inspire*, *Grammaire progressive*) aynı ağırlıkta değildir; **üç katmanlı süzgeçle** kullanılır:

| Katman | Dosyalar | Ne için kullanılır / sınır |
|---|---|---|
| **A · Pratik değeri yüksek (6 kitap)** | `03` ve `04-Diyaloglarla-Fransizca` (A1–B2), `05-Fransizca-Ozel-Ifadeler-A1-C2.md` (240+ deyim/kalıp), `07-Hikayelerle-Fransizca-A1-B2.md` (30 öykü), `11` ve `12-Sarkilarla-Fransizca` | Günlük konuşma senaryosu, deyim/kalıp seçimi, okuduğunu anlama ve çalışma kâğıdı kurgusu için verimli tamamlayıcı kaynak |
| **B · Yardımcı başvuru — teyit şart (3 kitap)** | `08-Fransizca-Kelime-Defteri.md`, `02-A1-A2-Seviye-Fransizca-Kitap.md`, `10-Fransizca-B1-B2-Seviye-E-Kitap.md` | Kelime taraması ve sade şema fikri verir; dil bilgisi derinliği yüzeyseldir. Orijinal PDF baskısındaki çekim hataları (*Je fait → Je fais*, *Nous sommes montons → Nous montons*, *Ils prendent → Ils prennent*, *Zehra est travaille → Zehra travaille*) `.md` dönüşümünde `✍️` ile onarılmıştır. **Asla ham PDF'ten kopyalama; onarılmış `.md` metnini kullan** |
| **C · Dolgu / genel rehber (3 kitap)** | `01-3-Aylik-…`, `06-Fransizca-Calisma-Rehberi-…`, `09-Yapay-Zeka-ile-…` | Kural, çekim ya da örnek cümle kaynağı olarak **kullanılmaz** (yalnız `09` içindeki konuşma/yazma senaryo başlıkları fikir verebilir) |

**Canva / butik PDF teknik tuzakları (yeni PDF incelerken zorunlu kontrol):**
1. **Türkçe küçük `i` düşmesi (`<0000>` null-byte CMap hatası):** Ham `pdftotext` çıktısında *Je suis étudiant* → *Je su s étud ant* olur. Metin katmanına körü körüne güvenme; `pdftoppm` görüntüsüyle karşılaştır.
2. **`â` (`0x01ff`) karakter kayması ve Romence `Ș/ș` kopması:** Bozuk `/ToUnicode` tablosu harfleri şifreli dizgiye çevirebilir veya `ş` harflerini sayfa sonuna yığabilir.
3. **Fransızca büyük harfte Türkçe noktalı `İ`:** Türkçe klavyeyle yazılmış başlıklarda *AVOİR, FAİRE, FİCHE D'ACTİVİTÉ, LES VERBES İRRÉGULİERS* hatası sıktır. Fransızcada büyük noktalı `İ` yoktur (`I`, `Î`, `Ï` vardır); taslakta sıfır olmalıdır.

---

## 3. Adım 2 — İki kanal ayrımı ve internet araştırması

### 3.1 İki kanalı karıştırma

| Özellik | Ana kanal (`_KILAVUZ/gun-NN.md`) | İkinci kanal (Kök `.md`: Pano, Rehber, DELF, Fiş/Ödev) |
|---|---|---|
| **Hedef ve yöntem** | YDS okuma/tanıma (gördüğünü anla) · 90 dk masa başı | Anlama + üretim (duy, söyle, yaz) · DELF A1/A2 ve sınıf sınavları |
| **Kapsam sınırı** | En çok **4 kural (`### 📌`), 20 kelime, 10 çoktan seçmeli soru**, sonda 3 soruluk sarmal geri dönüş. **Konuşma, serbest yazma ve TR→FR çeviri girmez** | Konu/ünite panosu, konuşma-yazma kalıpları, 40–60+ kelimelik mesaj şablonu, form doldurma, rol diyaloğu, oyun/fiş cevap anahtarı |
| **Künye görünürlüğü** | Kılavuzda `📘 Kitap s.N` görünür (`pdf-uret.py` PDF'te temizler) | Öğrenci metninde kitap adı, sayfa no, `Leçon 12`, `Doc. 2`, `Pano 07` **görünmez**; künye yalnız `<!-- Kaynak: … -->` yorumunda durur |
| **Simge kullanımı** | Yalnız 11 simgelik sabit sözlük: 📊 📌 🪤 📘 🎧 ✍️ ✅ ⬜ 🔊 📈 🎬 | Görev simgeleri (🪤 💡 ✍️ 🎤 🎧 📖 ✅ ⬜ 🔧) işlevsel olarak kullanılır; süs emoji yasaktır |

### 3.2 İnternet araştırması (yalnız son çare, ajan katmanında)

- **Ne zaman başvurulur:** Eldeki ders kitapları birbiriyle çeliştiğinde, fiilin edat rejimi / isim cinsiyeti / sayı-saat ulaması şüpheli olduğunda ya da "her zaman / asla" içeren genel bir kural yazılacağında.
- **Birincil kaynak listesi:**
  1. **Académie française** (*Dictionnaire de l'Académie française* ve *Dire, ne pas dire*) — standart kullanım ve dil tartışmaları.
  2. **BDL / Vitrine linguistique (OQLF)** — dil bilgisi, uyum, birleşme ve Fransızca noktalama kuralları.
  3. **Larousse** ve **Le Robert** — sözcük cinsiyeti, telaffuz (IPA doğrulaması → Türkçe harfli okunuşa çeviri), edat kullanımı.
  4. **France Éducation international (FEI)** ve **CEFR Companion Volume (2020)** — resmî DELF A1/A2 görev yapısı, kelime alt sınırı (A1 yazma mesajı ≥ 40 kelime; 19 ve altı = 0 puan) ve puanlama ızgaraları.
- **Kesin sınırlar:**
  - `ogretim_denetim.py` ve `fransizca_hazirlik.py` **ağsızdır**; araştırma yalnız ajan katmanında yapılır.
  - Web doğrulaması ders kitabının yerine geçmez; doğrulanan kural tarih, URL ve kısa alıntıyla araştırma notuna (`_SISTEM/ARASTIRMA/`) kaydedilir.
  - Gerçek öğrenci adı, ödevi veya kişisel veri içeren hiçbir metin dış aramaya ya da dış modele gönderilmez.

---

## 4. Adım 3 — Öğrenme ilkeleri ve iki ölçeğin ortak zemini

Sınaç'ın `references/ogretim.md` ölçeği ile Fransızca projesinin `_SISTEM/PDF-OLCEGI.md` + `DOKUMAN-TASARIMI.md` sistemi aynı kanıt tabanına dayanır. Üretilen her taslak şu sekiz ilkeyi somut yapıya çevirmelidir:

| İlke (dayanak) | Üretimde zorunlu karşılığı |
|---|---|
| **1. Bilişsel yük ve çözülmüş örnek** (Sweller) | Kural ile örneği ayırma ("aşağıdaki tabloya bak" yerine hemen yanında ver). Sıra daima: **kural → çözülmüş örnek → yarım çözümlü kalıp → çözümsüz alıştırma**. Aynı kuralı iki yerde tekrar anlatma |
| **2. Uzman ters etkisi** (Sweller ve ark. 2019) | Başlangıç (A1/A2) öğrencisinde Türkçe açıklama, okunuş ve cümle şeması tam destekle verilir; aynı belgede A1 ile B2 örneği karıştırılmaz |
| **3. Çoklu ortam ve bölümleme** (Mayer; Rey) | **Bir sayfada tek yeni konu.** Sütunlar aynı konunun parçalarıdır; ilgisiz iki konu yan yana konmaz. Tarihçe, kültür anlatısı, motivasyon cümlesi ve süs kutusu yazılmaz |
| **4. Kendini sınama ve aralıklı tekrar** (Dunlosky 2013) | Her konu kapalı kitap sınamayla biter ("Türkçesine bak, Fransızcasını kapatıp söyle/yaz", boşluk doldurma, karışık test). Cevap anahtarı sorunun üstünde değil, ayrı bölümde ya da `.cvp` şeridindedir; boşluk sayısı cevapla birebir tutar |
| **5. Kelime ve kalıp** (Nation; Lewis; Boers) | Kelime yığını yasaktır: günlük belgede **≤ 20 kelime**, ünite panosunda **ders başına 20–30 kelime**. Selamlaşma, tanıtma, sipariş, öneri kalıpları tek parça verilir ve en az bir üretim turuyla pekişir |
| **6. Ana dil ve ikili kodlama** (Nation; Paivio) | Her Fransızca öğenin yanında **Türkçe harfli okunuşu (`/…/`) ve Türkçesi** bulunur. Görsel yalnız somut kavramı/kareyi göstermek içindir; çevirinin yerini tutmaz |
| **7. Sınav ızgarası uyumu** (FEI DELF A1; CEFR) | Yazma görevinde **form doldurma** + **en az 40 kelimelik mesaj** (güvenli hedef 60+ kelime; hitap, 3 bilgi, veda, imza) açıkça modellenir; 19 kelime ve altının 0 puan aldığı hatırlatılır |
| **8. Okunabilirlik** (Australian Style Manual; WCAG) | Tablet/iPad PDF'inde gövde ≥ 11 pt (yoğun yatay panoda taban ≥ 9,5–12 pt, hiçbir sınıf `< 0.85rem` değil), tablo ≥ 9 pt; 8 pt altı yayınlanmaz |

> **Ölçek uyumu notu (`ogretim.md` ↔ `PDF-OLCEGI.md`):** İki ölçek aynı 8 boyutu ölçer. PDF yazı boyunda Sınaç'ın kalibreli punto aralığı kuralı (`ogretim_denetim.py`: en iyimser tahmin `< 7 pt` → HATA, en kötümser `< 9 pt` → UYARI) daha günceldir; `hedef:` ve `sinav:` frontmatter alanları Sınaç'ta eşdeğer kabul edilir.

---

## 5. Fransızca ev stili kuralları (yazarken uy)

1. **Türkçe cümleden başla, dil bilgisi terimi kullanma (`≤ 12` eşiği):**
   - Fransızca terimle (*subjonctif, participe passé, auxiliaire, infinitif, COD/COI*) başlama; öğrencinin kuracağı Türkçe ekten başla (*"Türkçede cümle `-dı/-di` ile bitiyorsa → …"*).
   - Cümle yapısını **KİM** (mavi/turkuaz) · **FİİL** (kırmızı/turuncu) · **GERİSİ** (yeşil) kutularıyla göster; tanımlığa *"şapka"*, mastara *"fiilin sözlük hâli"* de.
2. **Kural bloğu anatomisi:**
   - İlk cümle kuralın **ses/mantık gerekçesi**dir (*"`le animal` dili durdurur; `l'animal` tek nefeste akar"*).
   - Açıklama en çok 2–4 kısa cümledir; örnek tablosunda hedef yapı köşeli parantezle röntgenlenir (`Je vais **au** [à + le] cinéma.`).
   - Tuzak kutusu (`🪤 **Tuzak:** <yanlış> — <neden> — <doğrusu>`) yalnız gerçek sınav/kullanım karışıklıkları için yazılır.
3. **Üç sütun ve okunuş standardı:**
   - Ezber ve kelime tabloları **Fransızca (tanımlığıyla: `la gare`) · `/okunuş/` · Türkçe** düzenindedir; eril/dişil çiftler tek satırda (`acteur · actrice`) gösterilir.
   - Okunuş eğik çizgi içinde Türkçe harflerle yazılır: `ü` (*tu* `/tü/`), `ö` (*je* `/jö/`, *sœur* `/sör/`), `u` (*ou* `/u/`), `ş` (*ch* `/ş/`), `j` (*jour* `/jur/`), `y` (*fille* `/fiy/`), geniz `an · on · en · ön`, ulama `‿` (*les‿amis* `/le zami/` veya `/lezami/` — aynı belgede tek biçim).
   - Okunuşta ulama/bağlama hatalarına dikkat et: `une expérience` → `/ün eksperyans/` (çift `n` yok), `tu ajoutes` → `/tü ajut/` (`z` yok), `six euros` → `/si zöro/`.
   - Uzun okunuş (16+ kelime) oranı %15'i geçmemelidir; uzun cümleyi ikiye böl.
4. **Boş > yanlış ve kaynak dürüstlüğü:**
   - Kaynakta olmayan ama ünite kelimeleriyle kurulan her örnek `✍️` ile işaretlenir.
   - Doğrulanamayan bilgi için `⬜` konur (`TODO`, `FIXME`, `???` yayını durduran HATA'dır).
5. **Fransızca tipografi ve HTML/PDF hijyeni:**
   - Fransızcada çift parçalı noktalama (`?`, `!`, `:`, `;`) öncesinde boşluk bırakılır (`Ça va ?`, `Professeur : …`).
   - Fransızca büyük harfli sözcüklerde Türkçe noktalı `İ` ve Kiril benzer harfler (`е`, `а`, `о`, `р`, `с`) bulunmaz.
   - HTML `<div class="…">` içinde Markdown başlığı (`## …`), tablosu veya `**kalın**` kullanılacaksa hem iç hem dış kapsayıcı açılış etiketine `markdown="1"` yazılır ve tablonun üstünde/altında birer boş satır bırakılır; sayfa kıran boş etiketler (`<div class="sayfa2"></div>`, `<div class="rolsayfa"></div>`) tek satırda kapatılır.
   - `<i>…</i>` içinde `**kalın**` yazılmaz (`<b>` kullanılır).
   - Tablo CSS'inde kelimeyi harf harf bölen `overflow-wrap: anywhere` kullanılmaz (`overflow-wrap: normal; word-break: normal; hyphens: none`); kısa tablolar başlığıyla `break-inside: avoid` içinde tutulur, sayfa aşan tablolarda `<thead>` kullanılır.

---

## 6. Adım 4 — Ön-kontrol, Sınaç ölçümü ve yayın öncesi liste

Taslak yazıldığında sırasıyla şu iki komutu çalıştır:

```bash
# 1) Fransızca ev stili ön-kontrolü + Sınaç 8 boyut özeti
python3 <sinac-koku>/scripts/fransizca_hazirlik.py BELGE.md [--kip otomatik|gunluk|pano|afis-rehber|oyun-afisi|etkinlik-afisi|hikaye-oyunu] [--pdf BELGE.pdf]

# 2) Tam Sınaç denetimi (JSON karar ve tüm bulgular)
python3 <sinac-koku>/scripts/ogretim_denetim.py BELGE.md [--pdf BELGE.pdf] --alan dil --dil fr --json
```

### Hazırlık kontrol listesi (teslimden önce)

- [ ] **Mükerrerlik yok:** Çıktı kaydı ve ders notları dizini tarandı; aynı konuda mevcut belge varsa yeni dosya açmak yerine o güncellendi.
- [ ] **Frontmatter tam:** `baslik:`, `tur:` (`konu-anlatimi`, `rehber`, `ders-notu`, `pano`, `sinav`, `kelime-listesi` — Sınaç'ta geçerli türler; `alistirma` uyarı verir), `yon:` (`dikey` / `yatay`), `hedef:` (ya da `sinav:`) ve bağımsız kontrol sonrası `denetim: YYYY-AA-GG model` dolu.
- [ ] **Üçlü birim eksiksiz:** Her Fransızca cümlenin ve kelimenin yanında `/okunuş/` ve Türkçe karşılığı var; aynı kelimenin okunuşu belge boyunca tutarlı.
- [ ] **Terimsiz ve Türkçe çıkışlı:** Dil bilgisi terimi sayısı ≤ 12; kurallar Türkçe anlam/ekten başlayıp KİM–FİİL–GERİSİ ile kuruldu.
- [ ] **Sayısal yük sınırda:** Günlük belgede ≤ 4 kural · ≤ 20 kelime · ≤ 10 soru; ünite panosunda ders başına 20–30 kelime; sayfada tek yeni konu.
- [ ] **Kendini sınama ve cevap uyumu:** Kapalı kitap alıştırma/test bölümü var; her sorunun cevabı ayrı bölümde/şeritte ve boşluk sayısı cevapla birebir uyumlu.
- [ ] **Biçim ve PDF temiz:** Noktalı büyük `İ` (Fransızcada), Kiril harf, `TODO/???`, öğrenciye sızan iç etiket (`Cahier s.`, `Pano 07`) ve `markdown="1"` eksiği yok; PDF üretildiyse sayfalar görüntüye çevrilip taşma ve yarım sayfa gözle kontrol edildi.
- [ ] **Sınaç kararı:** `ogretim_denetim.py` çıktısında ENGEL = 0 ve HATA = 0.
