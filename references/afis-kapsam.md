# Kaynak afişle karşılaştırma

Kaynak belgeden öğretim hedeflerini, karşıt kalıpları, örnekleri, ilan verilerini, rol başına görev ve kısıtları, görsel sayısını çıkar. Taslaktaki kayıpları kaynak envanterine dahil etme. Yeni örnekleri ve kurmaca fiyatları açıkça belirt. Yeniden üretimde Markdown ön bilgisine `kapsam: zorunlu` yaz.

`BELGE.kapsam.json` dosyası aynı dizinde otomatik okunur. Başka bir taslağı aynı ölçütlerle kontrol etmek için `python3 scripts/fransizca_hazirlik.py ESKI.md --kapsam BELGE.kapsam.json --json` çalıştır. Örnek profil aşağıda.

```json
{"kurallar":[
 {"ad":"Konut kartları","sec":".ilanlar > article","adet":2,"resim":1,
  "icerik":[["studio","450 €"],["maison","jardin"]]},
 {"ad":"Karşılaştırma","sec":".ornek","icerik":[["moins cher","que"]]}
]}
```

- `sec` etiket, .sınıf veya tek düzey doğrudan çocuk seçicisidir. `adet` tam sayı (varsayılan 1), `resim` her öğede gerekli asgari açıklamalı görsel sayısıdır (varsayılan 0). Görsel için src ve alt içeren img veya role="img" ile aria-label gerekir.
- `icerik` her öğe için belge sırasıyla aranacak alt dizelerdir. Harf büyüklüğü, boşluk ve kesme işareti farkları normalleştirilir. Farklı anlatımları ve sayısal doğruluğu elle değerlendir. HTML yorumları, betikler ve basit gizli öğeler sayılmaz. Haricî CSS, resmin yüklenmesi ve anlamı otomatik doğrulanmaz. Sınıf değişikliğini içerik kaybıyla karıştırma.
- PDF üretildikten sonra JSON çıktısından `kapsam.kimlik` değerini al. Kaynak ile PDF'yi aynı ölçekte karşılaştır. Çizimlerin konuya uygunluğu, kesilen yüzler veya etiketler, baskı netliği, taşmalar, ikonların ayırt edilebilirliği ve rol tutarlılığını denetle.
- `BELGE.inceleme.json` içine `kimlik` ile birlikte `anlam`, `kirpma`, `cozunurluk`, `yerlesim`, `ikonlar` alanlarını yaz. Her biri için örnek biçim `{"uygun":true,"kanit":"Beş rol kartında yüzler ve görev satırları tam görünüyor."}`. Sorun varsa false kullan, düzelt ve tekrar incele. Bu kayıt elle beyanı gösterir. MD, profil ya da PDF değişirse kayıt geçersizleşir. Harici görsel değiştiğinde baskıyı yeniden üret.
- Tekrar çalıştır. Üst düzey karar ve çıkış kodu birlikte okunur. 0 uygun, 1 engel, 2 okuma veya profil hatası, 3 eksik denetim. `sinac` alanı sekiz boyutlu çekirdek sonucudur. Profil kullanılmadığında `kapsam` null olur.
