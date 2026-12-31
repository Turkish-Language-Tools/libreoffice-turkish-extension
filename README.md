# LibreOffice için Türkçe Dil Araçları

LibreOffice için yazım denetimi, heceleme, eş anlamlılar ve dil bilgisi denetimi: hepsi tek eklentide.

## Neler yapar?

### ✏️ Yazım denetimi
- Hatalı sözcükleri işaretler, öneri sunar ve sık yapılan yazım yanlışlarını tanır.
- Düzeltme işaretli (â, î, û) sözcükleri, güncel TDK eklemelerini ve kısaltmaları destekler.
- Türkçe Q ve F klavyeye göre öneri üretir.

### ✂️ Heceleme
- Satır sonlarında sözcükleri Türkçe hece yapısına uygun biçimde böler.

### 🔁 Eş anlamlılar
- Yaklaşık 50.000 maddelik sözlükle aynı sözcüğü tekrar tekrar kullanmaktan kurtarır.

### 📝 Dil bilgisi ve anlatım
1.000’den fazla kuralla metninizi gözden geçirir:

| Ne yakalar? | Örnek | Öneri |
|---|---|---|
| Soru eki | gelecekmisin | gelecek misin |
| Yazım kalıpları | Herşey | Her şey |
| Gereksiz sözcük | geri iade | iade |
| Çeviri kokan anlatım | arıyor olacağım | arayacağım |
| Yabancı sözcükler | feedback | geri bildirim |
| İngilizce yer adı | Warsaw’a gittim | Varşova’ya gittim |
| Yinelenen sözcük | test test | test |
| Noktalama | % 20 | %20 |

Tırnak, kesme imi, üç nokta gibi dizgi ayrıntıları için de öneriler sunar.

## Kurulum
1. `.oxt` dosyasını indirin.
2. LibreOffice’te **Araçlar → Uzantılar** menüsünü açın.
3. **Ekle** düğmesine basıp dosyayı seçin ve lisansı onaylayın.
4. LibreOffice’i tamamen kapatıp yeniden açın.

## Kullanım
- Metninizin dilinin **Türkçe** olduğundan emin olun (**Araçlar → Dil**).
- Yazım ve dil bilgisi denetimi için **F7**’ye basın.
- Bir uyarıyı susturmak için mavi çizgili sözcüğe sağ tıklayıp **Bu sözcükte bu kuralı yok say** ya da **Bu kuralı kapat** seçeneğini kullanın.
- Kural gruplarını, katı kipi ve kapattığınız kuralları LibreOffice seçeneklerindeki **Türkçe dil bilgisi denetimi** sayfasından yönetin.
- Eş anlamlılar için sözcüğün üzerindeyken **Ctrl+F7**’ye basın.
- Heceleme için paragraf ayarlarındaki **Metin Akışı** sekmesinden otomatik hecelemeyi açın.

> Linux’ta dil bilgisi denetimi çalışmazsa LibreOffice’in Python desteğinin (ör. `libreoffice-script-provider-python`) kurulu olduğunu kontrol edin.

## Sorun bildirme
- **Yanlış dil bilgisi uyarısı:** mavi çizgili sözcüğe sağ tıklayıp **Bu uyarı yanlış mı? Bildir…** seçeneğini kullanın. Form tarayıcıda açılır; yalnızca işaretlenen sözcükler, öneri, kural adı ve sürüm bilgileri doldurulur. Siz göndermeden bildirim oluşturulmaz.
- **Diğer sorunlar:** [bildirim sayfasından](https://github.com/Turkish-Language-Tools/libreoffice-turkish-extension/issues/new/choose) uygun formu seçin.

Bildirim için GitHub hesabı gerekir. Bildirimler herkese açıktır; kişisel bilgi yazmayın.

## Teşekkürler ve lisanslar

| Bileşen | Kaynak | Lisans |
|---|---|---|
| Yazım sözlüğü | [hunspell-tr](https://github.com/tdd-ai/hunspell-tr) | MPL 2.0 |
| Ek sözcük listeleri | [zemberek-nlp](https://github.com/ahmetaa/zemberek-nlp) | Apache 2.0 |
| Heceleme | P. A. MacKay, H. Turgut Uyar, S. Ekin Kocabaş, Mojca Miklavec, Muratcan Şimşek | MPL 2.0 |
| Eş anlamlılar | [mythes-tr](https://github.com/maidis/mythes-tr) (Anıl Özbek ve katkıcılar) | MPL 2.0 |
| Dil bilgisi denetimi | Turkish Language Tools | MPL 2.0 |

Ayrıntılar için `LICENSE_NOTICE.txt` dosyasına bakın.

- [`turkish-spellcheck`](https://github.com/Turkish-Language-Tools/turkish-spellcheck) (`modules/turkish-spellcheck`) — Hunspell spellchecker (`tr_TR.aff`, `tr_TR.dic`)
- [`turkish-hyphenator`](https://github.com/Turkish-Language-Tools/turkish-hyphenator) (`modules/turkish-hyphenator`) — TDK-aligned libhyphen patterns (`hyph_tr_TR.dic`)
- [`turkish-thesaurus`](https://github.com/Turkish-Language-Tools/turkish-thesaurus) (`modules/turkish-thesaurus`) — MyThes v2 thesaurus (`th_tr_TR_v2.dat`, `th_tr_TR_v2.idx`)
- [`turkish-grammar-checker`](https://github.com/Turkish-Language-Tools/turkish-grammar-checker) (`modules/turkish-grammar-checker`) — Lightproof Python-UNO grammar & style checker

## Alt Modül Kurulumu

```sh
git submodule add https://github.com/Turkish-Language-Tools/turkish-spellcheck.git modules/turkish-spellcheck
git submodule add https://github.com/Turkish-Language-Tools/turkish-hyphenator.git modules/turkish-hyphenator
git submodule add https://github.com/Turkish-Language-Tools/turkish-thesaurus.git modules/turkish-thesaurus
git submodule add https://github.com/Turkish-Language-Tools/turkish-grammar-checker.git modules/turkish-grammar-checker
```

```sh
git clone --recurse-submodules https://github.com/Turkish-Language-Tools/libreoffice-turkish-extension.git
```

## Yapı ve Sınama

```sh
make build   # Build hyphenation, spellcheck, and thesaurus submodules
make test    # Run all component test suites plus cross-submodule TDK sync check
make oxt     # Build and validate dist/tr-TR-language-tools-0.7.0.oxt
```

```sh
make oxt \
  SPELL_DIR=../turkish-spellcheck \
  HYPH_DIR=../turkish-hyphenator \
  THES_DIR=../turkish-thesaurus \
  GRAMMAR_DIR=../turkish-grammar-checker
```

## Lisanslama

This repository and packaging scripts are licensed under the **Mozilla Public License v2.0 (MPL-2.0)** — see [LICENSE.md](LICENSE.md). Component-level upstream attributions and license notices are preserved in [LICENSE_NOTICE.txt](LICENSE_NOTICE.txt) and inside each submodule repository.
