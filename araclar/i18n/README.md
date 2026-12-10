# Ortak anahtar tabanlı çeviri (i18n)

İngilizce sürümü olan bütün portföy projeleri (WDL, Emanet, Arıza Defteri, Diyalog, Nabız, Zimmet) bunu kullanır.
Eski DOM çevirmeninin (`araclar/ceviri`) yerini alır; neden bırakıldığı WDL `docs/15-ingilizce-surum.md`'de.

| Dosya | Ne | Nereye gider |
|---|---|---|
| `i18n.js` | çalışma zamanı (tarayıcı ve Node): `__('Metin {0}', [x])`, `__a()` nitelik, `__c('bağlam', 'Metin')`, `__v()` veri değeri, `__d()` saklı Türkçe metin (katalog deseni), `__n()` işaret (sunucu modül sabiti), ICU `plural`/`select`, `data-i18n`, `Intl` `tr-TR` → `en-GB`, İngilizcede `X-Dil: en` başlığı, `i18nEksik()` | projeye kopyalanır (`esitle.sh`) |
| `i18n-sunucu.mjs` | Node sunucusu: `i18nKur()` kataloğu ve `i18n.js`'i yükler, `dilleCalistir(req, fn)` istek dilini `AsyncLocalStorage`'a bağlar (yazma isteği Türkçe) | projenin `server/`'ına; `server/i18n.js` onu kendi katalog yoluyla çağırır |
| `i18n.py` | Python sunucusu: aynı katalog, `dil_ayarla()` (contextvar, istek başına), `__()`, `veri()`, `desen_cevir()` | Python projesine |
| `i18n_kontrol.py` | CI denetimi: eksik ileti, yer tutucu uyumu, İngilizcede Türkçe harf, `__()` dışında kalmış metin (etiket arasındaki tek kelime dahil), vurguyla bölünmüş cümle, statik HTML işareti; `--iskelet`, `--temizle` | projeye kopyalanır (`tools/i18n/`) |
| `gorunen_turkce.js` | Tarayıcı testi yardımcısı: İngilizce ekranda görünen Türkçe metin (Türkçe harf **ya da** katalogdaki Türkçe iletilerde geçip İngilizce karşılıklarda geçmeyen kelime: "gece", "oturum"). `i18n_kontrol.py` ham ASCII metni (`'kimse'`, `<option>2 hafta</option>`) her zaman ayırt edemez; bunu ekranda yakalar. Kullanım dosyanın başında | projeye kopyalanır (`tools/i18n/`); Emanet, Diyalog, WDL kullanıyor, pilotlar 16 Aralık'tan sonra |
| `donustur.mjs` | tek seferlik geçiş: JS'i ayrıştırıp metni `__()`'ye sarar (sunucu dosyasında modül düzeyi `__n()`), statik HTML'i işaretler, kataloğu eski sözlükten üretir | burada kalır (`npm ci` gerekir) |
| `donustur_py.py` | Python için aynısı (AST): f-string, `+`, `.format`; kimlik dizesi, şablon, SQL ve modül sabiti sarılmaz | projeye de kopyalanır (denetleyici kullanır) |
| `birlestir.mjs` | `<b>` ile bölünmüş cümleyi tek iletide birleştirir | burada kalır |
| `esitle.sh` | `i18n.js` ve denetleyiciyi projeye kopyalar | |

Proje ayarı `i18n.json`:

| Anahtar | Ne |
|---|---|
| `kaynaklar`, `html`, `css` | taranan JS ve HTML; CSS'teki sınıf adları metin sayılmaz |
| `sunucu_kaynaklar` | Node sunucu dosyaları: modül düzeyi metin `__n()` (başlangıçta dil yok) |
| `py_kaynaklar`, `py_ice_aktar`, `veri_kaynaklar` | Python sunucusu; örnek veri dosyaları |
| `katalog`, `dokunma`, `dokunma_desen`, `turkce_izin` | katalog yolu; çevrilmeyecek metinler; İngilizcede de kalan özel adlar |
| `harici_json`, `harici_json_alanlar`, `harici_metin` | başka servisin verisi (ör. Nabız'da Arıza Defteri ana verisi, Nabız Analiz cümleleri): katalogda karşılığı zorunlu |
| `haric_cagri` | ilk argümanı adres olan proje işlevleri (`api('cagri/' + id)`) |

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
- İstemcinin öğe yardımcısı (`el()`) metin çocuğunu `__d()`'den geçirir; kullanıcının yazdığı metin `translate="no"` öğede durur.
- Küçük harfe çevrilecek ad önce `__d()`'den geçer; ad listesi `Intl.ListFormat` ile ("ve" / "and"); yüzde `%36` / `36%`.
- Ekranda doğrulama: her projenin İngilizce tarayıcı testi `i18nEksik()` boş ve görünen metinde Türkçe harf yok (kişi adları
  ve izinli özel adlar hariç) diye denetler. Statik denetim kaynağı görür, bu test çalışırken birleşeni.

## Test
```bash
node --test araclar/i18n/i18n.test.mjs
(cd araclar/i18n && npm ci) && node --test araclar/i18n/donustur.test.mjs
python3 -m unittest araclar/i18n/test_i18n_kontrol.py araclar/i18n/test_i18n_py.py araclar/i18n/test_donustur_py.py
```
