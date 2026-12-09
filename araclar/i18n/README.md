# Ortak anahtar tabanlı çeviri (i18n)

İngilizce sürümü olan bütün portföy projeleri (WDL, Emanet, Arıza Defteri, Diyalog, Nabız, Zimmet) bunu kullanır.
Eski DOM çevirmeninin (`araclar/ceviri`) yerini alır; neden bırakıldığı WDL `docs/15-ingilizce-surum.md`'de.

| Dosya | Ne | Nereye gider |
|---|---|---|
| `i18n.js` | çalışma zamanı: `__('Metin {0}', [x])`, `__a()` nitelik, `__c('bağlam', 'Metin')`, ICU `plural`/`select`, `data-i18n` statik HTML, `Intl` `tr-TR` → `en-GB`, `i18nEksik()` | projeye kopyalanır (`esitle.sh`) |
| `i18n_kontrol.py` | CI denetimi: eksik ileti, yer tutucu uyumu, İngilizcede Türkçe harf, `__()` dışında kalmış metin (etiket arasındaki tek kelime dahil), vurguyla bölünmüş cümle, statik HTML işareti; `--iskelet`, `--temizle` | projeye kopyalanır (`tools/i18n/`) |
| `donustur.mjs` | tek seferlik geçiş: JS'i ayrıştırıp metni `__()`'ye sarar, statik HTML'i işaretler, kataloğu eski sözlükten üretir | burada kalır (`npm ci` gerekir) |
| `birlestir.mjs` | `<b>` ile bölünmüş cümleyi tek iletide birleştirir | burada kalır |
| `esitle.sh` | `i18n.js` ve denetleyiciyi projeye kopyalar | |

Proje ayarı `i18n.json`: `kaynaklar`, `html`, `css` (sınıf adları metin sayılmaz), `katalog`, `dokunma`, `dokunma_desen`.

## Kurallar
- Türkçe metnin kendisi anahtardır. Değişken `{0}` ile girer; metni `+` ile parçalamayın.
- Sayıyla birleşen adın İngilizcesi çoğullu yazılır: `"{0} raf": "{0, plural, one {# rack} other {# racks}}"`.
- Cümle ortasındaki vurgu yer tutucudur: `__('… {0}ilk{1} tipe …', ['<b>', '</b>'])`.
- Katalog elle düzenlenir; `donustur.mjs` kataloğu küçültmez, `--temizle` yalnız koddan kalkan iletiyi siler.

## Test
```bash
node --test araclar/i18n/i18n.test.mjs
(cd araclar/i18n && npm ci) && node --test araclar/i18n/donustur.test.mjs
python3 -m unittest araclar/i18n/test_i18n_kontrol.py
```
