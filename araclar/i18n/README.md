# Ortak anahtar tabanlı çeviri (i18n)

İngilizce sürümü olan bütün portföy projeleri (WDL, Emanet, Arıza Defteri, Diyalog, Nabız, Zimmet) bunu kullanır.
Eski DOM çevirmeninin (`araclar/ceviri`) yerini alır; neden bırakıldığı WDL `docs/15-ingilizce-surum.md`'de.

| Dosya | Ne | Nereye gider |
|---|---|---|
| `i18n.js` | çalışma zamanı (tarayıcı ve Node): `__('Metin {0}', [x])`, `__a()` nitelik, `__c('bağlam', 'Metin')`, `__v()` veri değeri, `__d()` saklı Türkçe metin (katalog deseni), `__n()` işaret (sunucu modül sabiti), ICU `plural`/`select`, `data-i18n`, `Intl` `tr-TR` → `en-GB`, İngilizcede `X-Dil: en` başlığı, `i18nEksik()` | projeye kopyalanır (`esitle.sh`) |
| `i18n.py` | Python sunucusu: aynı katalog, `dil_ayarla()` (contextvar, istek başına), `__()`, `veri()`, `desen_cevir()` | Python projesine |
| `i18n_kontrol.py` | CI denetimi: eksik ileti, yer tutucu uyumu, İngilizcede Türkçe harf, `__()` dışında kalmış metin (etiket arasındaki tek kelime dahil), vurguyla bölünmüş cümle, statik HTML işareti; `--iskelet`, `--temizle` | projeye kopyalanır (`tools/i18n/`) |
| `donustur.mjs` | tek seferlik geçiş: JS'i ayrıştırıp metni `__()`'ye sarar (sunucu dosyasında modül düzeyi `__n()`), statik HTML'i işaretler, kataloğu eski sözlükten üretir | burada kalır (`npm ci` gerekir) |
| `donustur_py.py` | Python için aynısı (AST): f-string, `+`, `.format`; kimlik dizesi, şablon, SQL ve modül sabiti sarılmaz | projeye de kopyalanır (denetleyici kullanır) |
| `birlestir.mjs` | `<b>` ile bölünmüş cümleyi tek iletide birleştirir | burada kalır |
| `esitle.sh` | `i18n.js` ve denetleyiciyi projeye kopyalar | |

Proje ayarı `i18n.json`: `kaynaklar`, `html`, `css` (sınıf adları metin sayılmaz), `katalog`, `dokunma`, `dokunma_desen`.

## Kurallar
- Türkçe metnin kendisi anahtardır. Değişken `{0}` ile girer; metni `+` ile parçalamayın.
- Sayıyla birleşen adın İngilizcesi çoğullu yazılır: `"{0} raf": "{0, plural, one {# rack} other {# racks}}"`.
- Cümle ortasındaki vurgu yer tutucudur: `__('… {0}ilk{1} tipe …', ['<b>', '</b>'])`.
- Katalog elle düzenlenir; `donustur.mjs` kataloğu küçültmez, `--temizle` yalnız koddan kalkan iletiyi siler.

## Sunucu metni (Emanet ve Node projeleri)
- İstek dili: tarayıcı İngilizce kipte `X-Dil: en` gönderir; sunucu isteğin başında dili ayarlar (Python contextvar,
  Node AsyncLocalStorage + `globalThis.I18N_DIL`). Önbellek anahtarına dil girer.
- **Yazma istekleri Türkçe çalışır**: saklanan metin (günlük, mesaj) tek dilde kalır; ekranda `__d()` katalog deseninden çevirir.
- Kimlik olarak da kullanılan metin (karşılaştırma, sözlük anahtarı) sarılmaz; seçenek `value`'su her zaman Türkçe.
- Örnek veri adları veri değeridir: katalogda karşılığı olur, `__d()`/`__v()` ya da `__()` argümanı olarak çevrilir.

## Test
```bash
node --test araclar/i18n/i18n.test.mjs
(cd araclar/i18n && npm ci) && node --test araclar/i18n/donustur.test.mjs
python3 -m unittest araclar/i18n/test_i18n_kontrol.py araclar/i18n/test_i18n_py.py araclar/i18n/test_donustur_py.py
```
