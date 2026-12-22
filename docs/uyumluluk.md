# Sınaç 2.3.7 • Uygulamanıza göre kullanım

## ChatGPT, Claude veya başka bir sohbet ekranı

Aşağıdaki tek mesajı kopyala. Bağlantının yanına başlatma isteğini de yaz. Rehber veya ders notu yüklemek zorunlu değildir.

```text
Sınaç’ı bu sohbette başlat. https://raw.githubusercontent.com/mesutbsdgn/sinac/main/SINAC-CHATGPT.md rehberini sonuna kadar oku ve uygula. Tanıtım yapma. Açamazsan bunu söyle ve puansız olarak doğruluk, hedefle uyum, seviye, ezber ve kavrama, okunaklılık, sıra ve akış, kendini sınama ve verimlilik açısından incele. Notumu verdiysem doğrudan incele, vermediysem çalışma modunu bildir ve notumu iste. Dosya yüklememi şart koşma.
```

İstersen [depo adresini](https://github.com/mesutbsdgn/sinac) “Bu depodaki SINAC-CHATGPT.md rehberini oku ve Sınaç’ı başlat” isteğiyle gönder. Eski bir sürüme sabitlenmiş TXT adresi o sürümü açar. Yeni komutlar için güncel bağlantıyı kullan.

Tam rehber okunduğunda kısa bir karşılama ve çalışma modu görünür. Rehbere erişilemiyorsa yalnızca mesajdaki ölçütler kullanılır. Tam akış için [rehberi](../SINAC-CHATGPT.md) sohbete kopyalayabilir veya istersen [TXT olarak indirebilirsin](https://github.com/mesutbsdgn/sinac/releases/download/v2.3.7/SINAC-CHATGPT.txt). Komutlar sohbet içi kısaltmalardır. Örneğin “Sınaç, beni sına” ile `/sina` aynı amaçla kullanılır.

Bu yol elle inceleme içindir. Özel GPT oluşturman, GitHub hesabı açman veya bilgisayarına program kurman gerekmez. Sohbet eki sonraki konuşmalara otomatik taşınmayabilir. [ChatGPT'de beceri erişimi](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) hesap ve çalışma alanına bağlıdır.

## Python çalıştırabilen sohbetler

[Motorlu ZIP paketini indir](https://github.com/mesutbsdgn/sinac/releases/download/v2.3.7/SINAC-CHATGPT.zip). Kaynağı kontrol et ve yalnızca güvendiğin paketi çalıştır. Sohbet ZIP kabul ediyorsa paketle birlikte anonim notunu yükle. Aşağıdaki isteği gönder.

> Bu sohbette Python ve ZIP erişimin varsa resmi Sınaç paketini boş bir çalışma dizinine aç. sinac/SINAC-CHATGPT.md ile sinac/SKILL.md dosyalarını oku. sinac/scripts/kurulum_doktoru.py --json çalıştır. Hazırsa kendi ders notumu gerçek motorla denetle ve motorun JSON çıktısını da ver. Çalıştıramazsan bunu belirt. Elle incelemede puan verme.

ZIP kabul edilmiyorsa metin rehberini kullan. Belgenin yalnızca metni görülebiliyorsa sayfa düzeni, resimler ve punto için ölçüm verme. PDF denetimi Poppler gerektirir. ZIP Python yorumlayıcısı, kişisel kitaplık, model anahtarı veya üçüncü taraf paket içermez.

## Beceri yükleyebilen uygulamalar

ZIP içinde tek bir sinac klasörü ve onun kökünde SKILL.md vardır. [Agent Skills biçimini](https://agentskills.io/specification) destekleyen araçlarda bu klasörü beceri dizinine taşı. [Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) veya ChatGPT hesabında beceri yükleme seçeneği varsa uygulamanın izin verdiği paket biçimini kullan. Kabul edilmezse metin rehberine dön. Bir klasörü okuma, yerel Python çalıştırma ve PDF araçlarına erişim ayrı izinlerdir.

| Ortam | Klasör |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/sinac` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/sinac` |
| [OpenCode](https://opencode.ai/docs/skills/) | Projede `.opencode/skills/sinac` veya ortak `~/.agents/skills/sinac` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/sinac` veya ortak `~/.agents/skills/sinac` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | Kişisel `~/.copilot/skills/sinac` veya proje içinde `.github/skills/sinac` |
| Diğer Agent Skills istemcileri | Uygulamanın tanıdığı beceri dizininde `sinac/SKILL.md` |

Aynı istemcinin taradığı birden çok dizine kopyalama. [İşletim sistemine göre kurulum ve güncelleme](kurulum.md) bölümünde komutlar var. Kurulumdan sonra “Sınaç ile ornekler/ilk-not.md dosyasını denetle” de. Örneğin 19. satırında bilinçli bir hata var.

### Claude Code eklentisi

Tek beceri yerine [Claude Code eklenti paketini](https://github.com/mesutbsdgn/sinac/releases/download/v2.3.7/SINAC-CLAUDE-CODE.zip) de kullanabilirsiniz. Paketi boş bir klasöre açın. İçinde README.md ve .claude-plugin dizini olan klasörde `claude --plugin-dir .` çalıştırın. Bu oturumda `/sinac:sinac` ile çağırın. Bu paket Claude Code içindir. Claude web için tek beceri paketini veya sohbet rehberini seçin.

## Yerel MCP bağlantısı

MCP üzerinden yerel stdio sunucusu başlatabilen istemciler için isteğe bağlıdır. Araç yalnız düz metin ve Markdown alır. PDF sayfası, afiş karşılaştırması veya dosya yolu almaz. İnternet sunucusu açmaz. Sohbet uygulamasının veriyi nasıl işlediği kendi ayarlarına bağlıdır. Kişisel veri göndermeyin.

Python 3.12 ile ayrı bir ortamda [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) 1.x kurun. Bu ek bağımlılık yalnızca MCP içindir.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install "mcp>=1.30,<2"
```

Windows PowerShell'de `py -3.12 -m venv .venv` ve `.venv/Scripts/python.exe -m pip install "mcp>=1.30,<2"` kullanın.

Yerel MCP ayarlarında komut olarak sanal ortamdaki Python'un tam yolunu, argüman olarak scripts/sinac_mcp.py dosyasının tam yolunu verin. Aşağıdaki örnek mcpServers kullanan istemciler içindir. İki yolu kendi dosya konumlarınızla değiştirin.

```json
{
  "mcpServers": {
    "sinac": {
      "command": "/tam/yol/sinac/.venv/bin/python",
      "args": ["/tam/yol/sinac/scripts/sinac_mcp.py"]
    }
  }
}
```

Araç listesinde `sinac_denetle` görünmelidir. `metin` alanına ders notunun içeriğini verin. Örnek istek için `{"metin":"# Örnek\nTODO"}` kullanabilirsiniz. Araç yer tutucu hatası vermelidir. Yalnız uzak HTTP bağlantısı kabul eden uygulamalarda yerel stdio kullanılamaz. Bu durumda metin rehberini kullanın.

## Terminal

```bash
python3 scripts/kurulum_doktoru.py
python3 scripts/ogretim_denetim.py ornekler/ilk-not.md --json
```

Kurulum doktorundan 0, kasıtlı hata içeren örnekten 1 beklenir. Git çalışma kopyasından dağıtım dosyalarını üretmek için `python3 scripts/paketle.py --cikti dist` çalıştırın. [Kullanım koşulları](../LICENSE) geçerlidir.
