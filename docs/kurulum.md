# Sınaç • Kurulum ve ilk denetim

ChatGPT veya Claude sohbetinden dosya yüklemeden başlamak için [tek mesajı](../BASLAT.txt) kopyalayın. Ayrıntılar için [sohbet rehberini ve indirme seçeneklerini](uyumluluk.md) açın. Elle inceleme kurulum gerektirmez.

Temel denetim için Python 3.9 veya üstü yeterlidir. Aşağıdaki komutlarla indirmek ve güncellemek için Git gerekir. Yalnızca bir kurulum yolu seçin. Ders notlarınızı kurulum klasörünün dışında saklayın.

## Codex'e yapıştırın

> https://github.com/mesutbsdgn/sinac deposundaki Sınaç becerisini kur. Önce mevcut sinac kurulumunu kontrol et ve varsa üzerine yazma. Skill-installer ile depo mesutbsdgn/sinac, yol --path . ve ad --name sinac kullan. Bulduğun veya kurduğun klasörde scripts/kurulum_doktoru.py dosyasını Python ile çalıştır. Temel denetim sonucunu ve isteğe bağlı eksikleri ayrı ayrı göster. Özel kitaplığım yoksa kitaplıksız devam et.

Sonraki konuşma turunda “Sınaç ile ornekler/ilk-not.md dosyasını denetle” yazın. Beceri görünmezse yeni bir oturum açın ve doktorun çalıştığı dizinde SKILL.md bulunduğunu doğrulayın. Doktor komut satırındaki kurulumu test eder. Uygulamanın beceri listesini ayrıca kontrol edin.

## Terminalden kurulum

[Codex](https://developers.openai.com/codex/skills/) için örneklerdeki dizini kullanın. [Claude Code](https://code.claude.com/docs/en/skills) kullanıyorsanız `.agents` yerine `.claude` yazın. [OpenCode](https://opencode.ai/docs/skills/) için ilgili proje kökünde `.opencode/skills/sinac` seçin. Proje içi kurulumda beceriyi kendi deponuza yanlışlıkla eklemeyin. Uygulamasız kullanımda herhangi bir ayrı dizin seçebilirsiniz.

### macOS

Terminal'de `python3 --version` ve `git --version` komutlarını deneyin. Homebrew kullanıyorsanız eksik araçları `brew install python git` ile kurabilirsiniz.

```bash
SINAC="$HOME/.agents/skills/sinac"
git clone https://github.com/mesutbsdgn/sinac.git "$SINAC"
python3 "$SINAC/scripts/kurulum_doktoru.py"
```

### Linux

Debian ve Ubuntu'da eksik araçlar için `sudo apt install git python3 python3-venv` kullanabilirsiniz.

```bash
SINAC="$HOME/.agents/skills/sinac"
git clone https://github.com/mesutbsdgn/sinac.git "$SINAC"
python3 "$SINAC/scripts/kurulum_doktoru.py"
```

### Windows • PowerShell

[Git](https://git-scm.com/downloads) ve [Python](https://www.python.org/downloads/windows/) kurulu olmalı. Yeni bir PowerShell penceresinde `git --version` ve `py -3 --version` çalıştırın. Yalnızca `python` komutu varsa aşağıdaki `py -3` yerine onu kullanın.

```powershell
$Sinac = Join-Path $HOME ".agents/skills/sinac"
git clone https://github.com/mesutbsdgn/sinac.git "$Sinac"
py -3 -X utf8 "$Sinac/scripts/kurulum_doktoru.py"
```

## İlk denetim

Doktorun son satırında **Temel denetim hazır** görmelisiniz. İsteğe bağlı eksikler Markdown notlarını denetlemenizi engellemez. Kurulum klasöründe örneği çalıştırın.

```bash
python3 scripts/ogretim_denetim.py ornekler/ilk-not.md
```

Windows'ta `python3` yerine `py -3 -X utf8` kullanın. [Örnek notta](../ornekler/ilk-not.md) kasıtlı bir eksik var. [Beklenen sonuç](../ornekler/ilk-rapor.md) 19. satırda bir hata. Doktorun çıkış kodu 0 ise temel kurulum hazır, 1 ise eksiktir. Belge denetimi için kodlar farklıdır. 0 uygun, 1 yayına engel, 2 kullanım veya okuma hatası, 3 eksik denetim anlamına gelir.

## İsteğe bağlı araçlar

**PDF denetimi.** Poppler içindeki pdftotext ve pdfimages ölçüm için, pdftoppm ise sayfaları görüntülemek için kullanılır. macOS'ta `brew install poppler`, Debian ve Ubuntu'da `sudo apt install poppler-utils` çalıştırabilirsiniz. Windows'ta Poppler dağıtımının bu üç yürütülebilir dosyayı içeren dizinini kullanıcı PATH değişkenine ekleyin. Yeni terminal açıp doktoru tekrar çalıştırın.

**Afiş üretimi.** Sınaç klasöründeyken ayrı bir Python ortamı oluşturun. [Playwright](https://playwright.dev/python/docs/intro) ile Chrome veya Chromium kullanılır. Yalnızca PDF üretiminde WeasyPrint yedek motor olabilir. PNG için tarayıcı gerekir.

macOS ve Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install Markdown playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python scripts/kurulum_doktoru.py
.venv/bin/python scripts/fransizca_afis_uret.py assets/fransizca-etkinlik-afisi-sablon.md --cikti "$HOME/afis.pdf" --png "$HOME/afis.png"
```

Windows PowerShell

```powershell
py -3 -m venv .venv
.venv/Scripts/python.exe -m pip install Markdown playwright
.venv/Scripts/python.exe -m playwright install chromium
.venv/Scripts/python.exe -X utf8 scripts/kurulum_doktoru.py
.venv/Scripts/python.exe -X utf8 scripts/fransizca_afis_uret.py assets/fransizca-etkinlik-afisi-sablon.md --cikti "$HOME/afis.pdf" --png "$HOME/afis.png"
```

**Fransızca kaynaklar.** Kitaplık yoksa ders notu ve afiş hazırlayabilirsiniz. Kaynak taraması otomatik olarak atlanır. Kitaplığınız olsa da şu komutla yalnızca incelenecek ifadeleri listeleyebilirsiniz.

```bash
python3 scripts/fransizca_kaynak.py --kitapliksiz --belge assets/fransizca-etkinlik-afisi-sablon.md --rapor inceleme.md
```

Kaynak karşılaştırması yapılmadığında 3 döner. Eşleşme sayısı hesaplanmaz. Kitap kullanmak için `--proje-kok` ile içinde `KITAPLIK/03_GRAMER` veya `KITAPLIK/01_DERS-KITAPLARI` gibi alt dizinlerde Markdown kaynakları bulunan üst klasörü gösterin. Hatalı bir yol verirseniz 2 döner. Kişisel belgeler depoya dahil değildir.

## Güncelleme ve kaldırma

Git ile kurduysanız kurulum dizininde `git status --short` çıktısını kontrol edin. Yerel değişikliklerinizi yedekleyin. `git pull --ff-only` çalıştırıp doktoru tekrarlayın. Git bilgisi bulunmayan Skill Installer kurulumlarında eski klasörü önce beceri arama dizinlerinin dışına taşıyın, sonra aynı yöntemle tekrar kurun. Kendi ayarlarınızı ve düzeltme defterinizi koruyun.

Kaldırmak için yalnızca Sınaç klasörünü beceri dizinlerinin dışına taşıyın ve yeni oturumda listeden kalktığını doğrulayın. Gerekiyorsa yedeği geri taşıyabilirsiniz. Paylaşılan Python, Git veya Poppler kurulumlarını kaldırmanız gerekmez.
