# Çok dilli arayüz el kitabı

Bir uygulamayı ikinci bir dilde sunmanın yolları: kod içinde çeviri anahtarları, ekrana çıkarken sözlükle çevirme, kalıplar (sayı, tarih, ad), sağdan sola diller, çevirinin test edilmesi. Kural: kullanıcının verisi (sütun adları, bölüm adları, girdiği metin) çevrilmez; yalnız uygulamanın kendi yazıları çevrilir. İkincisi: "çevrildi" demek için ekranı o dilde gerçekten açıp gezmek gerekir; tarama araçları yanılabilir.

## Sıfırdan: çeviri neden zor?

### i18n ve l10n
**Ne işe yarar:** İki ayrı iş. **i18n** (internationalization, uluslararasılaştırma): kodu birden çok dile hazır hâle getirmek; yazıları koddan ayırmak, sayı ve tarihi biçimlendirilebilir yapmak. **l10n** (localization, yerelleştirme): belli bir dil ve bölge için içeriği hazırlamak; çeviri, para birimi, tarih biçimi, örnek veriler.
**Karşılaştırma:** i18n: bir kez yapılır; kod değişir; geliştiricinin işi
l10n: her dil için yapılır; sözlük ve ayar değişir; çevirmenin işi
**Anahtar:** i18n kodu hazırlar, l10n dili doldurur, harf sayısı kısaltması (i + 18 harf + n)

### Metin, yerel ayar ve veri ayrımı
**Ne işe yarar:** Ekranda üç tür yazı vardır: (1) uygulamanın yazıları (düğme, menü, hata iletisi) çevrilir; (2) yerel ayara bağlı biçimler (1.234,56 ya da 1,234.56; 07.12.2026 ya da 12/07/2026) dile göre değişir; (3) kullanıcının verisi (müdürlük adı, sütun başlığı, formül) olduğu gibi kalır.
**Dikkat:** En sık hata üçüncüyü çevirmektir: "Toplama" bir depo bölümünün adıysa "Picking" yapılırsa rapor kullanıcının kendi sistemiyle eşleşmez.
**Senin projelerinde:** Bütçe ve ShiftFlow'un tarayıcı arayüzünde veri taşıyan öğeler `translate="no"` ile işaretlendi; çeviri betiği onlara dokunmuyor. ShiftFlow masaüstünde seçim kutularının değersiz öğeleri ve tablo hücreleri sarılmadı, çünkü orada sütun adları duruyor.
**Anahtar:** uygulama yazısı çevrilir, biçim yerel ayara uyar, veri dokunulmaz

### Anahtar mı, kaynak metin mi?
**Ne işe yarar:** Çeviriyi bağlamanın iki yolu var. **Anahtar:** kodda `t("menu.save")` yazılır, her dilin dosyasında `menu.save` karşılığı vardır. **Kaynak metin:** kodda doğrudan Türkçe metin yazılır (`"Kaydet"`), İngilizce sözlük bu metni anahtar sayar (`"Kaydet" → "Save"`).
**Karşılaştırma:** Anahtar (`t("menu.save")`): kod dilden bağımsız; yeni projede baştan; eski kodu baştan yazmak gerekir
Kaynak metin (gettext tarzı): eski koda sonradan eklenir; metin değişince anahtar da değişir
**Alternatifler:** gettext (.po dosyaları), i18next, Qt Linguist (.ts dosyaları), ICU MessageFormat.
**Senin projelerinde:** İlk sürümlerde kaynak metin ekrana çıkarken sözlükle çevriliyordu (DOM çevirmeni). Aralık 2026'da WDL, Emanet, Arıza Defteri, Diyalog, Nabız ve Zimmet **kaynak metin anahtarlı çağrıya** taşındı: kod yine Türkçe okunur ama her metin işaretli, `__('Kaydet')`. Böylece hem kod okunur kalır hem de denetim kaynaktan yapılabilir. Bütçe ve ShiftFlow'da ekran çevirisi sürüyor.
**Anahtar:** anahtar baştan, kaynak metin sonradan, metin değişince sözlük de, işaretli çağrı denetlenir

### Sayı ve tarihin dili
**Ne işe yarar:** Türkçede ondalık virgül, binlik nokta; İngilizcede tersi. Tarih gün.ay.yıl ya da ay/gün/yıl. Para biriminin yeri ve boşluğu da dile göre değişir.
**Nasıl:**
```js
new Intl.NumberFormat("tr-TR").format(1234.5)   // "1.234,5"
new Intl.NumberFormat("en-US").format(1234.5)   // "1,234.5"
new Intl.DateTimeFormat("en-GB").format(new Date(2026, 11, 7)) // "07/12/2026"
```
**Senin projelerinde:** Bütçe'nin tarayıcı arayüzü sayıları `window.BUTCE_LOCALE`'e göre biçimliyor. Excel raporlarında sayı bir hücre biçimidir; Excel onu kullanıcının kendi ayarıyla gösterir, bu yüzden raporda sayıya dokunulmadı.
**Dikkat:** Sayıyı metin olarak birleştirip yazma ("1.234 TL"); biçimi en son, ekrana çıkarken uygula.
**Anahtar:** Intl, yerel ayar, biçim en son

## Ekranda çevirme yöntemleri

### Tarayıcıda: __() çağrısı ve katalog (anahtar tabanlı)
**Nerede:** WDL, Emanet, Arıza Defteri, Diyalog, Nabız, Zimmet · ortak `ysfdurak.com/araclar/i18n/i18n.js`, projede `i18n-en.js` (katalog)
**Ne işe yarar:** Her arayüz metni kodda bir çağrıdır: `__('Plan kaydedildi.')`, değişkenle `__('{0} raf seçildi', [n])`. Türkçe kipte çağrı metni olduğu gibi döndürür (yalnız `{0}` yerine değeri koyar); İngilizce kipte katalogdan karşılığını bulur. Nitelik için `__a()` (HTML kaçışlı), aynı Türkçenin iki anlamı için `__c('raf katı', 'Kat')`. Statik HTML'de `<span data-i18n>Ekranlar</span>`.
**Akış:** Kod `__('{0} hata', [3])` çağırır → dil `en` → katalogda `"{0} hata": "{0, plural, one {# error} other {# errors}}"` → çoğul seçilir → "3 errors". Katalogda yoksa metin Türkçe kalır ve `i18nEksik()` listesine düşer (test bunu okur).
**Karşılaştırma:** Ekran çevirmeni (MutationObserver): koda dokunmaz, hızlı kurulur; çoğulu, söz dizimini ve tuvale çizilen metni çözemez, eksik ancak ekranda görülür
`__()` çağrısı: her metin kodda işaretli; çoğul ve bağlam var; denetim kaynaktan yapılır; eski kodu taşımak için araç gerekir
**Dikkat:** Metni `+` ile parçalama (`n + ' hata'`): İngilizcede ek değil kelime gelir ve çoğul seçilemez. Cümle ortasındaki `<b>` yer tutucudur, ayrı çağrı değil.
**Anahtar:** __(), katalog, Türkçe metin anahtar, i18nEksik, data-i18n

### Tarayıcıda: MutationObserver ile canlı çeviri (eski yol)
**Nerede:** Bütçe ve ShiftFlow tarayıcı demoları · `web/i18n.js`, `web/i18n-en.js`
**Ne işe yarar:** Sayfa her değiştiğinde (yeni kart, tablo, ileti) tarayıcı haber verir; betik yeni metin düğümlerini sözlükle çevirir. Uygulama kodu Türkçe yazmaya devam eder.
**Akış:** Uygulama Türkçe metin yazar → MutationObserver değişikliği bildirir → betik metni sözlükte arar (tam eşleşme → kalıp → parçalara bölme) → bulursa yerine yazar → `translate="no"` işaretli öğeyi atlar
**Dikkat:** Çeviri kendi yazdığı metni yeniden çevirmeye kalkmasın (sonsuz döngü); her metnin çevrildiği işaretlenir. `title`, `placeholder` gibi öznitelikler de çevrilmeli: ilk sürümde `textarea` ipuçları atlanmıştı.
**Senin projelerinde:** Altı projede bu yoldan `__()` çağrısına geçildi; nedenleri "Çoğul, vurgu ve söz dizimi" bölümünde. Haftalık tarama (`tara.py` → `eski-cevirmen`) bu yolu kullanan depoyu bulgu sayar.
**Anahtar:** MutationObserver, sözlük, translate="no", öznitelik

### Masaüstünde: Qt yöntemlerini sarmak
**Nerede:** ShiftFlow · `shiftflow/ui/dil.py`, `shiftflow/ui/dil_en.tsv`
**Ne işe yarar:** Pencereler kurulmadan önce Qt'nin metin yöntemleri (`QLabel.setText`, `QPushButton` kurucusu, `QAction`, menü, sekme, ipucu, ileti kutusu) sarılır; ekrana giden her metin önce `T()`'den geçer.
**Nasıl:**
```python
# app.py: dil seçimi pencerelerden ÖNCE kurulur
dil.set_language(dil.chosen_language(QSettings("ShiftFlow", "DataStudio")))
if dil.LANG == "en":
    dil.install()
```
**Dikkat:** Liste ve tablo öğeleri sarılmaz (veri taşır); bu yüzden veri kümesi listesinin alt satırı ("Rapor · 40 satır") ve komut paleti elle `dil.T()` ile çevrilir. Seçim kutusunda yalnız değeri ayrı saklanan öğeler (`addItem(metin, değer)`) çevrilir; değer koddadır, metin yalnız etikettir.
**Senin projelerinde:** Dil, Görünüm menüsünden seçilir ve yeniden açılınca geçerli olur; çalışırken değiştirmek bütün pencereleri yeniden kurmayı gerektirirdi.
**Anahtar:** monkeypatch, pencereden önce kur, liste elle, değerli seçim kutusu

### Excel makrosunda: T() ve sözlük modülü
**Nerede:** Bütçe · `makro/vba/MakroDil.bas`, üretilen `MakroDilSozluk.bas`, kaynak `makro/dil/arayuz_en.tsv`
**Ne işe yarar:** VBA'da hazır çeviri altyapısı yok. Her ileti, düğme yazısı ve liste öğesi `T("...")` ile yazılır; Türkçe seçiliyken `T` metni olduğu gibi döndürür. Sözlük Python aracı tarafından VBA koduna üretilir (VBA dosyaları cp1254; diğer harfler `ChrW` ile).
**Dikkat:** `T()` unutulan her çıkış noktası Türkçe kalır. Windows denemesinde düğme yazıları (`.Caption`) ve ay listesi bu yüzden Türkçe kalmıştı; artık CI'daki denetim `T(` olmadan `.Caption =` satırını hata sayıyor.
**Anahtar:** T(), üretilen sözlük modülü, cp1254, Caption denetimi

### Rapor dosyalarını çevirmek
**Nerede:** Bütçe · `python/rapor_dili.py`; makroda `RaporuCevir`
**Ne işe yarar:** Excel raporu her zaman Türkçe üretilir, kaydetmeden hemen önce sayfa adları ve etiketler çevrilir. Sayfa adı değişince formüllerdeki başvurular, veri doğrulama, koşullu biçim, tanımlı adlar ve grafik kaynakları da güncellenir.
**Akış:** Türkçe rapor üretilir → sayfa adları eşlemeyle değişir → formül başvuruları güncellenir → etiket hücreleri sözlükle çevrilir → gizli kimlik sayfasına `dil=en` yazılır → okurken bu işaret görülünce rapor bellekte Türkçeye döndürülür
**Dikkat:** Formülün içinde anahtar olarak geçen bir metni (ör. "Müdürlük toplamı" satırını arayan EŞLEŞTİR) çevirirsen formül bozulur. Power Query şablonunda bu yüzden 538 formül farklı çıkmıştı; o metinler çeviri dışına alındı.
**Senin projelerinde:** Doğrulama: Türkçe ve İngilizce rapor LibreOffice'te yeniden hesaplanıp karşılaştırıldı; Python raporunda 102.696, Power Query şablonunda 236.726 formülün sonucu aynı.
**Anahtar:** üret sonra çevir, başvuruları güncelle, dil işareti, formül eşitliği

## Kalıplar ve parçalama

### Sayı ve adların kalıpla çevrilmesi
**Ne işe yarar:** "1.500 satır" ile "40 satır" için ayrı sözlük satırı yazılmaz. Metindeki sayılar `{n}`, tırnaklı adlar `{q}`, aylar `{m}` yapılır; "{n} satır" anahtarı bulunur, karşılığı "{n} rows" yazılır, sayılar geri konur.
**Nasıl:**
```text
✓ Yüklendi (1.250 satır)   →  anahtar: ✓ Yüklendi ({n} satır)
'Toplanan' için yeni ad:   →  anahtar: {q} için yeni ad:
```
**Dikkat:** Tarih "2026-11-10" tek sayı mı üç sayı mı? Her araçta aynı karar verilmeli; ShiftFlow'da önceki karakter rakamsa eksi işareti sayının parçası sayılmıyor (`{n}-{n}-{n}`).
**Anahtar:** {n} sayı, {q} ad, {m} ay, aynı kural her yerde

### Bulunamayan metni parçalamak
**Ne işe yarar:** Tam eşleşme yoksa metin ayraçlarından bölünür ve parçalar ayrı aranır: satır sonu, " · ", " — ", "; ", cümle sonu, "ad: değer". Başındaki durum işareti (✖ ⚠ ✓ ·) ve sonundaki üç nokta ayrılır.
**Dikkat:** Sondaki nokta önce ayrılınca son cümle sözlükte noktasız aranır ve bulunamaz; ShiftFlow'da ara sonuç bandının son cümlesi bu yüzden Türkçe kalıyordu.
**Anahtar:** ayraçla böl, işareti ayır, son cümlenin noktası

### Parça çevirinin tehlikesi
**Ne işe yarar:** Son çare olarak metnin içindeki bilinen ifadeler ("@ sütun" gibi) değiştirilir. Kısa ifadeler yanlış yerde eşleşir: "@ sütun" → " columns" kuralı "sütunu" kelimesini "columnsu" yaptı.
**Kural:** Parça kuralı az ve uzun tutulur; tek kelimelik parça kuralı koyma.
**Anahtar:** son çare, uzun ifade, tek kelime tehlikeli

### Çoğul, vurgu ve söz dizimi (ICU MessageFormat)
**Ne işe yarar:** Türkçede "1 hata", "3 hata"; İngilizcede "1 error", "3 errors". Sözlük tek bir karşılık verir, çoğulu bilemez. ICU MessageFormat bunu karşılığın içine yazar: `{0, plural, one {# error} other {# errors}}` (`#` sayının yeri). Seçim için `{0, select, ...}`.
**Nasıl:**
```js
__('{0} raf, {1} koridor', [r, k])
// katalog: "{0, plural, one {# rack} other {# racks}}, {1, plural, one {# aisle} other {# aisles}}"
__('Tanımlanırsa her adres kapsamı uyan {0}ilk{1} tipe aittir.', ['<b>', '</b>'])
// katalog: "If defined, each location belongs to the {0}first{1} type whose scope matches."
```
**Dikkat:** Türkçede fiil sonda, İngilizcede başta: `'… uyan ' + '<b>ilk</b>' + ' tipe aittir'` üç parça çevrilirse "first" cümlenin yanlış yerinde kalır. Vurgu cümlenin içindeyse tek ileti, etiket yer tutucu. WDL'de böyle 55 cümle bulundu (denetim artık bunu hata sayar).
**Anahtar:** ICU, plural, select, #, vurgu yer tutucu, tek cümle tek ileti

### Eski kodu taşımak: ayrıştırıcıyla dönüştürme
**Nerede:** `ysfdurak.com/araclar/i18n/donustur.mjs`, `birlestir.mjs`
**Ne işe yarar:** 2.000 metni elle `__()` içine almak hem uzun hem hataya açık. Dönüştürücü JavaScript'i ayrıştırır (acorn: kodu ağaca çevirir), `'Toplam ' + n + ' adres'` zincirini tek iletiye (`__('Toplam {0} adres', [n])`) çevirir, HTML kuran dizede etiketleri bırakıp yalnız metni sarar, nesne anahtarına, karşılaştırmaya, `querySelector` argümanına dokunmaz; yalnız değişen aralığı yeniden yazar (magic-string), biçim bozulmaz. İngilizce kataloğu eski sözlükten, eski çevirmeni Node'da çalıştırarak üretir.
**Dikkat:** Üretilen dosyayı yeniden üreten araç elle eklenen içeriği silmemeli: bir çalıştırmada katalog boşaldı ve 93 elle çeviri kayboldu. Araç artık kataloğu küçültmez; kullanılmayan girdiyi yalnız denetleyicinin `--temizle` seçeneği siler.
**Anahtar:** AST, acorn, magic-string, codemod, katalog küçülmez

## Kalite

### Çeviriyi test etmek
**Ne işe yarar:** Üç katman: (1) sözlük biçim denetimi (boş karşılık, çift anahtar, bozuk JSON/TSV); (2) ekran taraması: uygulamayı İngilizce açıp ekranda Türkçe kalan metni listelemek; (3) gerçek bilgisayarda elle gezme.
**Senin projelerinde:** ShiftFlow'da `tools/dil_tarama.py` bütün pencereleri açar; Türkçe harf içeren ya da kaynak koddaki bir metnin aynısı olan yazıyı bildirir. `tests/test_ui_dil_tarama.py` bunu kabul edilmiş veri listesiyle (`tests/dil_izinli.txt`) karşılaştırır. Bütçe'de `tools/dil-kontrol.mjs` tarayıcı sözlüğünü, `vba_araclari.py kontrol` makroyu denetler.
**Dikkat:** İlk ShiftFlow taraması yalnız Türkçe harf arıyordu; "Temizle", "Tip", "Rapor paketleri" gibi kelimeleri kaçırdı ve Windows denemesine kadar fark edilmedi. Bir taramaya güvenmeden önce onu bilerek bozup (sözlükten bir satır silip) yakaladığını gör.
**Senin projelerinde (anahtar tabanlı):** `tools/i18n/i18n_kontrol.py` CI'da kaynaktan çalışır: koddaki her `__()` iletisi katalogda mı, `{0}` sayısı ve süslüler uyuyor mu, İngilizcede Türkçe harf var mı, `__()` dışında kalmış metin var mı (`<th>Ad</th>` gibi etiket arasındaki tek kelime dahil), vurguyla bölünmüş cümle var mı, statik HTML işaretli mi. Tarayıcı testi İngilizce kipte ekranları gezer ve hata yollarını (bozuk dosya, geçersiz girdi) bilerek tetikler; hata iletileri yalnız bir şey ters gidince çıkar.
**Anahtar:** sözlük denetimi, ekran taraması, bozup dene, gerçek bilgisayar, kaynaktan denetim, hata yolunu tetikle

### Dil seçimi nereden gelir?
**Ne işe yarar:** Kullanıcının dili birkaç yerden okunabilir: adres (`?lang=en`), kayıtlı ayar, tarayıcının dili (`Accept-Language`), işletim sistemi dili.
**Karşılaştırma:** Adres parametresi: paylaşılabilir bağlantı; demo ve vitrin için iyi
Kayıtlı ayar: kullanıcı bir kez seçer; masaüstü uygulama
Tarayıcı dili: kendiliğinden; İngilizce tarayıcılı Türk kullanıcıyı yanlış dile atar
**Senin projelerinde:** Pusula'da tarayıcı dilinden otomatik seçim denendi ve geri alındı: şirket bilgisayarlarında tarayıcı çoğu zaman İngilizce, kullanıcı Türk. Dil adresle (`?lang=en`) ya da MCP aracında `dil` bağımsız değişkeniyle seçiliyor.
**Anahtar:** adres, ayar, tarayıcı dili yanıltır

### MCP yanıtlarında dil
**Nerede:** Pusula · `server/mcp.js`
**Ne işe yarar:** Yapay zekâ aracı yanıtı hangi dilde alırsa kullanıcıya o dilde anlatma eğilimindedir. Her araca `dil` bağımsız değişkeni eklendi; varsayılan bağlantı adresindeki `?lang=en`, sonra demo dili, sonra Türkçe.
**Dikkat:** Kimlik ve durum alanları (`id`, `email`, `durum`, `oncelik`) çevrilmez; model bunları sonraki çağrıda geri gönderir, çevrilirse eşleşmez.
**Anahtar:** dil bağımsız değişkeni, kimlik alanı çevrilmez, varsayılan zinciri

### Hangi projeye İngilizce sürüm?
**Ne işe yarar:** Her proje çevrilmeye değmez; çeviri bakım yükü getirir (her yeni metin iki yerde).
**Karşılaştırma:** Çevir: hedef kitle dil bağımsız (iş takibi, Excel raporlama, depo araçları); portföyde yabancı işverene gösterilecek
Çevirme: içerik Türkçeye ya da Türkiye'ye özgü (mevzuat, Türkçe ders, Türk kullanıcıya hitap eden eğitim)
Sonra: önce Türkçe ürün otursun, çeviri sonraki sürümde
**Senin projelerinde:** Pusula, Bütçe Sapması, ShiftFlow İngilizce; Kesit, Aday ve İngilizce Atölyesi Türkçe kaldı (Türk kullanıcıya hitap ediyor). Yeni projede bu karar kapsam aşamasında konuşulur.
**Anahtar:** bakım yükü, hedef kitle, kapsamda karar
