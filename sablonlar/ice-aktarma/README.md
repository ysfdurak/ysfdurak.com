# İçe aktarma: ortak çatı paket 1

Türkçe Excel'den gelen CSV'yi ve Excel'den yapıştırılan metni okuyan, dışa aktarmayı geri okunur yazan tek kaynak
(`docs/YOL_HARITASI.md` "Ortak çatı", 19 Aralık 2026 kararı). Hata defterinde bu konudaki 7 tekrarın kuralı burada bir kez uygulanır.

- **Dosyalar:** `ice-aktarma.mjs` (tarayıcı ve Node, bağımlılık yok), `ice_aktarma.py` (yalnız standart kütüphane). İkisi aynı
  davranır ve aynı vaka dosyasıyla (`vakalar.json`) sınanır: `node --test sablonlar/ice-aktarma/ice-aktarma.test.mjs`,
  `python3 -m unittest sablonlar/ice-aktarma/test_ice_aktarma.py`. Sürüm iki dosyanın başında `SURUM`.
- **Eşitlik testi:** `test_ice_aktarma.py` içindeki `Esitlik` sınıfı iki eşi 2.000 tohumlu rastgele CSV'de karşılaştırır
  (`esitlik_uret.py` üretir, `esitlik-kos.mjs` ve `esitlik_kos.py` koşar); sağlam dosyalarda hakem üreticinin yazdığı hücreler ve
  Python `csv` (strict). Bu üç dosya projelere kopyalanmaz.
- **Projeye kopyalama:** `bash sablonlar/ice-aktarma/esitle.sh <proje> <hedef yol>`; hedef `.py` ise Python eşi, `.js`/`.mjs`
  ise JS kopyalanır (ör. `web/js/ice-aktarma.js`, `lib/ice-aktarma.mjs`, `paket/ice_aktarma.py`). TypeScript projesi `.mjs`
  kopyayı içe aktarır, tür dosyası (`.d.mts`) yanında gelir. Modül yükleyemeyen sayfada (çift tıklamayla açılan dosya) sona `--klasik` eklenir: aynı kod
  `IceAktarma` nesnesiyle gelir (`ice-aktarma.klasik.cjs`, `klasik-uret.mjs` üretir). Kopya elle değişmez; haftalık güvenlik taramasındaki `kopya-sapma` kuralı ayrılan kopyayı bildirir.

**Kural:** Projede paketin kapsadığı iş için ayrı kod yazılmaz. Hata önce burada düzeltilir (vaka `vakalar.json`'a eklenir,
iki uygulama da geçer), `SURUM` artar, sonra `esitle.sh` ile projelere yayılır. Projeye özgü olan (hangi alanlar zorunlu, satırın
iş kuralı, ileti metinleri) projede kalır.

## Kapsadığı

| Konu | İşlev (Python: snake_case) | Kural |
|---|---|---|
| Kodlama | `metinCoz(baytlar)` | UTF-8 BOM, UTF-16 LE/BE BOM, katı UTF-8, olmazsa Windows-1254. NUL bayt ya da çok denetim karakteri: `metin-degil`. Zip: `xlsx`, OLE: `xls` |
| Kodlama kuşkusu | `kodlamaSuphesi(baytlar)` | Windows-1254 diye okunan dosyada başka kod sayfası izi: `tanimsiz-bayt`, `baska-kod-sayfasi` ya da `null`. Yarım kalmış UTF-8 ise `metinCoz` `kodlama` hatası verir (1254 diye okuyup her harfi bozmaz) |
| Ayraç | `ayracSec(metin)`, `ayracBul(metin)` | `; \t , \|` içinden bütün tablo için bir kez, tırnak dışında sayarak; `sep=;` bildirimi; tek sütundaki "1,5" ayraç sayılmaz, `2024,2025` ve `1,2,3` sütundur. Üstteki rapor adı ve alttaki dip satırı oylanmaz; başka ayraçla okununca sayı hücresinde kalan virgül ondalıktır. Kapanmayan tırnak adayın oyunu düşürmez; tek sütunlu dosyada `tekSutun: true` döner ve hücre içi `;` bölünmez. `ayracSec` seçimi gerekçesiyle döner: `{ayrac, kesin, diger?, ust, alt, adaylar}` |
| Ham satırlar | `satirlariOku(metin, {ayrac})`, `satirlaraAyir(metin)` | `{satirlar, ayrac, uyarilar}`; kapanmayan tırnakta `kapanmayan-tirnak` hatası. Ters bölüyle kaçırılmış ayraç (`Tanzania\, United…`) satır genişliğini düzeltiyorsa tanınır ve `ters-bolu-kacis` uyarısı çıkar. Başlığı kendi kuralıyla bulan proje (Kıyas, Otopano, ShiftFlow) bunu kullanır. `satirlaraAyir` eski dönüşüyle (`{satirlar, ayrac}`, Python'da ikili) ve sessiz haliyle durur; yeni kod `satirlariOku` çağırır |
| Başlığın yeri | `baslikBul(satirlar, alanlar)`, `baslikSatiriBul(satirlar, alanlar)` | `{indeks, uyarilar}` ya da yalnız indeks (0 tabanlı, boş dosyada -1). `alanSayisiDenetle`'ye bu indeks verilir, 0 yazılmaz |
| Alan sayısı (K4) | `alanSayisiDenetle(satirlar, baslikIndeksi, ayrac)` | `{genislik, atlananlar: [{satir, neden, alan, beklenen, hucreler}], doldurulanlar: [satir], onayGerekir, uyarilar}`. Fazla alanlı satır atlanır (yarıdan çoğu fazlaysa `baslik-uyusmuyor` hatası); sonda eksik alan boş hücre sayılır; hücreleri sütun türüne uymayan kısa satır (alan ortadan düşmüş) atlanır; kısa satırlar yarıdan çoksa `onayGerekir`. `baslikIndeksi` -1: başlık yok |
| Tam liste yazma | `yazmaEngeli(t)` | Listede olmayanı pasife alan, hurdaya ayıran, silen akış yazmadan önce çağırır. `null` değilse yazma durur: `{onayGerekir, satirlar: [{satir, neden}]}` |
| Listede olmayanı kapatma | `kapanacaklar(mevcutAnahtarlar, gelenAnahtarlar, {satirlar, onaylanan})`, `kapanacakMetni(k, dil)` | Okuyucudan bağımsız ikinci kapı: `{kapanacak, sayi, mevcut, oran, bosAnahtarlar, onayGerekir, kapat}`. Yazmadan önce hesaplanır ve gösterilir; yalnız `kapat` kapatılır. Aşağıda |
| Cümleler | `uyariMetni(u, dil)`, `kodMetni(kod, dil)` | Uyarı ve neden kodlarının Türkçe (`'tr'`) ve İngilizce (`'en'`) cümlesi, kipsiz: kullanıcıya kod gösterilmez, kopyada metin değiştirilmez |
| Başlıksız | `veriSatiriMi(hucreler)` | Dolu hücrelerinin hepsi sayı ya da tarih olan satır başlık olamaz |
| CSV | `csvAyristir(metin, ayrac)` | RFC 4180; tırnak yalnız hücre başında açılır (`12" boru` düz metin) |
| Başlık | `baslikAnahtari`, `basliklariEsle(basliklar, alanlar)`, `baslikSatiriBul` | "ID" → `id` (ıd değil), "EMAIL", "İl", BOM; başlık ilk satırda olmayabilir; boş başlık "Sütun C", tekrar " (2)" |
| Sayı | `sayiCoz(v, dil)`, `sayiOku(v, dil)`, `sutunuCoz(degerler, dil)` | Arayüz dilinin yazımı; iki türlü okunabilen `belirsiz` döner (aşağıda) |
| Örnek satır | `ornekSatirMi(hucreler)` | `ÖRNEK`, `ÖRNEK-1`, `sample_2` hücresi ya da "Örnek …" ile başlayan satır alınmaz |
| Bütün tablo | `tabloOku(girdi, secenekler)` | Hücreler metin kalır (baştaki sıfır korunur); sessiz atma yok |
| Dışa aktarma | `csvHucre(v, {ayrac, dil})`, `csvYaz(satirlar, …)` | `= + - @` sekme, CR ile başlayan metne `'` (OWASP); `-5` gibi sayı metnine değil. `tabloOku` korumayı geri alır |

### tabloOku

```js
import { tabloOku, sayiCoz, IceAktarmaHatasi } from './ice-aktarma.js';
const t = tabloOku(new Uint8Array(await dosya.arrayBuffer()), { alanlar: { sicil: ['Sicil No'], eposta: ['E-posta', 'Email'] } });
// t.satirlar: [{ satir: 4, hucreler: [...], kayit: { sicil: '0012', eposta: '…' } }]   satir = Excel'deki satır numarası
// t.atlananlar: [{ satir: 3, neden: 'ornek' }, { satir: 7, neden: 'bos-satir' }, { satir: 9, neden: 'uzun-hucre', sutun: 'Not' },
//                { satir: 12, neden: 'alan-fazla', alan: 5, beklenen: 4, hucreler: ['A2', 'Somun', 'M8', '7,25', 'Izmir'] }]
// t.uyarilar: [{ kod: 'alan-sayisi', sayi: 1, fazla: 1, eksik: 0, ilk: 12, beklenen: 4, veri: 40 }]   metni: uyariMetni(u)
// t.doldurulanlar: [18]; t.onayGerekir: false   (true ise kullanıcı önizlemeyi onaylamadan kaydedilmez)
// t.baslikSatiri: 1, t.baslikHucreleri: ['Sicil No', …]   başlık yapılan satır; arayüz gösterir, "ilk satır başlık" kutusunu sunar
// t.ozet: { veri: 40, okunan: 37, atlanan: 3, doldurulan: 1 }   okunan + atlanan = veri (her zaman); doldurulan okunanın içinde
// t.eksik: bulunamayan alanlar; t.eslenmeyenler: hiçbir alana gitmeyen sütunlar (kullanıcıya gösterilir)
```

Seçenekler: `ayrac`, `alanlar`, `baslikSatiri` (Excel satır no), `enCokSatir` (100 000), `enCokBayt` (50 MB),
`enUzunHucre` (32 767), `ornekDenetimi` (açık), `bosBaslik` (`'Sütun {harf}'`),
`baslikVar` (`false`: ilk dolu satırdan başlayarak her satır veridir; `true`: sayı satırı da başlıktır; verilmezse paket karar verir). Sınır aşılınca kesip almaz, hata verir.

### Tam liste akışı: iki kapı

Dosyayı "listenin tamamı" sayan akış (listede olmayanı pasife alan, hurdaya ayıran, silen) iki kapıdan geçer. Birincisi ikincisinin yerine geçmez:

1. **`yazmaEngeli(t)`** okuyucunun gördüğü sorunda yazmayı durdurur. `null` olması dosyanın tam olduğunu GÖSTERMEZ: tırnak içinde yutulan satır
   geçerli CSV'dir, sağlam bir dosyanın kendisi de eksik satırla gelmiş olabilir.
2. **`kapanacaklar(...)`** dosya ne kadar sağlam okunursa okunsun çalışır. Kapanacak kayıtlar yazmadan önce tek tek gösterilir, onaylanmadan hiçbiri kapanmaz.

```js
const engel = yazmaEngeli(t); if (engel) throw …;                       // hiçbir şey yazılmaz
const k = kapanacaklar(aktifKodlar, t.satirlar.map(s => kodYap(s.kayit.kod)),   // HER satır: uygulamanın reddettikleri de
  { satirlar: t.satirlar.map(s => s.satir), onaylanan: istek.kapatOnay });
yaz(eklenenVeDegisen);                                                  // onayı beklemez
k.kapat.forEach(kapat);                                                 // onaysız istekte boştur
return { …, kapanacak: { ...k, metin: kapanacakMetni(k, dil) } };       // MCP ve toplu komut da bu listeyi döndürür
```

- Kapanacak yoksa `onayGerekir` false: gereksiz soru sorulmaz.
- Onay "evet" değil, kullanıcının GÖRDÜĞÜ anahtarların listesidir: arada eklenen kayıt onaysız kapanmaz, listede olan kayıt onaylansa da kapanmaz.
- Anahtarı boş satır varsa `kapat` hep boştur, onay da yetmez: o satırın hangi kayda ait olduğu bilinmez. Satır numarası `bosAnahtarlar`'da.
- Uygulamanın reddettiği satırın (geçersiz miktar, çelişki) anahtarı da `gelenAnahtarlar`'a girer; yoksa kaydı "listede yok" sayılırdı.

### Hatalar ve nedenler

`IceAktarmaHatasi` (`kod`, `ayrinti`): `bos`, `xlsx`, `xls`, `metin-degil`, `kodlama`, `bayt-siniri` ve `satir-siniri`
(`ayrinti: {sinir, bulunan}`), `baslik-yok`, `kapanmayan-tirnak` (`{satir, dosyaSatiri}`: kayıt numarası ve tırnağın açıldığı
fiziksel satır), `baslik-uyusmuyor` (`{beklenen, bulunan, sayi, veri, yon}`). Atlanan satır nedeni: `bos-satir`, `ornek`,
`uzun-hucre`, `alan-fazla`, `alan-eksik` (son ikisi `alan`, `beklenen` ve ham `hucreler` ile). Türkçe varsayılan metinler
`HATA_METINLERI`'nde; proje kodu kendi i18n anahtarına çevirir.

### Uyarılar

`tabloOku` ve `satirlariOku` dosyayı okur ama sessiz kalmaz: `uyarilar` listesi boş değilse arayüz **her birini gösterir**
(`uyariMetni(u)` Türkçe varsayılan metni verir; proje `u.kod` ile kendi diline çevirebilir).

| `kod` | Ne zaman | Alanlar |
|---|---|---|
| `alan-dolduruldu` | Sonunda alan eksik satırlar boş hücreyle dolduruldu | `sayi`, `ilk`, `beklenen`, `veri` |
| `onay-gerekir` | Satırların yarısından çoğu başlıktan kısa: boş son sütunlar mı yazılmamış, ortadan sütun mu düşmüş, dosyadan anlaşılmaz (`onayGerekir: true`) | `sayi`, `beklenen`, `veri` |
| `alan-sayisi` | Fazla alanlı ya da ortadan alanı düşmüş satırlar atlandı; toplamlar eksik olabilir | `sayi`, `fazla`, `eksik`, `ilk` (Excel satırı), `beklenen`, `veri`, `yutulan` (varsa) |
| `ayrac-belirsiz` | İkinci bir ayraç da dosyayı tutarlı bölüyor; kullanıcı ayracı elle seçebilmeli (`ayrac` seçeneği) | `ayrac`, `diger`, `adaylar` |
| `baslik-yok-gibi` | İlk dolu satırın bütün hücreleri sayı ya da tarih: başlık yapılmadı, sütunlar numaralandı (`baslikSatiri: 0`). Başlık gerçekten oysa `baslikSatiri` seçeneğiyle verilir | `satir` |
| `baslik-iki-katli` | Üst üste iki satır da başlığa benziyor, hiçbir sütunun türü seçimi doğrulamıyor. `ust`: grup adı sayılan üst satır; `alt`: başlık yapılmayan alt satır. Yanlışsa `baslikSatiri` seçeneğiyle verilir | `satir`, `ust` ya da `alt` |
| `kodlama-supheli` | Dosya Windows-1254 diye okundu ama başka kod sayfası izi var; harfler bozuk olabilir | `neden` |
| `ters-bolu-kacis` | Ters bölüyle yazılmış ayraç hücre içi sayıldı | `sayi` |
| `cok-satirli-hucre` | Çok satırlı hücrenin içindeki satır tablonun satırına benziyor (sütun türleri ve ilk sütunun yazımı): yanlış yerdeki tırnak çifti satır yutmuş olabilir. Satır alınır | `sayi`, `ilk`, `satirlar`, `yutulan`, `yutulanlar` |
| `kayma-supheli` | Satırda ötekilerden fazla ayraç var ama fazlası boş hücreye denk geliyor, ya da son sütunu yer yer boş tabloda hücreler bir sağa kaymış görünüyor. Satır alınır | `sayi`, `ilk`, `beklenen`, `veri`, `satirlar` |

Kural (K4): sütun kaydırılmaz. Fazla alanlı satır **alınmaz**, `atlananlar`'da hücreleriyle döner. Kısa satır **atılmaz**: boş son
hücresinin ayracını yazmayan dosya sağlamdır; doldurulur ve sayılır. Yalnız hücreleri sütunların baskın türüne (sayı, tarih, saat)
uymuyorsa alan ortadan düşmüştür ve satır atlanır. Tırnak içindeki satır sonu, ayraç ve `""` geçerlidir (RFC 4180); yalnız dosya
sonuna kadar kapanmayan tırnak hatadır.

**Bilinen sınır:** başlıksız dosya yalnız ilk satırı tümüyle sayı ya da tarihse tanınır; ilk satırında metin olan başlıksız
dosyada (`K0000;Parça 0;IZM;1`) o satır yine başlık olur; bu yüzden `baslikHucreleri` gösterilir ve `baslikVar: false` sunulur.
Ortadan alanı düşen satır türü aynı bir sütuna kayıyorsa (iki metin sütunu) fark edilmez, doldurulanlar arasında sayılır: ölçümde kaymış
satırların %8'i, sağlam satırlar da kısaysa %28'i. İlk sütunu metin olan tabloda dip not ("Rapor sonu") da kısa satırdır: doldurulup alınır.
Tırnağın yuttuğu satır her zaman anlaşılamaz: tek tırnak çifti konmuş 1.000 dosyanın 983'ünde söylenir; kaçan, ilk sütunu ad ya da tür olan
küçük tablolardır. Gerçek çok satırlı not taşıyan 1.000 dosyanın 12'sinde yanlış alarm çıkar. Fazla alanlı satır, son hücresi yazılmamış ve kaydığı
sütun aynı türdeyse söylenmez (bozuk satırların %12'si). Bu yüzden kapatma `kapanacaklar` onayına bağlıdır.
Üst satırı başlık kadar geniş rapor adı (`Rapor;;x`) başlık sanılabilir. Kodlama kuşkusu sezgiseldir: Orta Avrupa (1250) gibi 1254'e çok
benzeyen kod sayfaları tanınmaz. BOM'suz UTF-16 `metin-degil` hatası verir.

### Sayı ve belirsizlik

`sayiCoz(v, dil)` → `{deger, durum, adaylar?, yuzde?}`, durum `sayi | bos | gecersiz | belirsiz`; `dil` `'tr'`, `'en'` ya da
`null` (bilinmiyor).

- Yazım tek okumaya izin veriyorsa okunur: `1.234.567`, `1.234,56`, `1,234.56`, `1,5`, `0,500`, `12.5`.
- Tek ayraç ve ardından tam 3 rakam iki türlü okunur. Ayraç dilin binlik ayracıysa binliktir (tr `1.500` = 1500, en `1,500` =
  1500); değilse ya da dil bilinmiyorsa **tahmin edilmez**: `{durum: 'belirsiz', adaylar: [1.5, 1500]}`. Proje kullanıcıya
  "1,500 hücresi 1,5 mi 1500 mü?" diye sorar ya da satırı nedeniyle reddeder. `sayiOku` belirsizde `null` döner.
- Türkçe Excel'in CSV'ye yazdığı 1,125 (bir virgül yüz yirmi beş) tek başına `belirsiz`tir. Sütunun bütün değerleri
  `sutunuCoz(degerler, dil)` ile okunursa aynı sütundaki tek okunuşlu hücre ("2,5") virgülün ondalık olduğunu gösterir ve
  hücre `{deger: 1.125, durum: 'sayi', sutundan: true}` döner. Kanıt yoksa ya da çelişiyorsa belirsiz kalır.
- `₺`, `TL`, `$`, `€` atılır; `%15` 15 döner ve `yuzde: true`; `(1.234)`, `(-1.234)`, `1.234-`,
  `−1.234` (U+2212) ve sayıya bitişik `–1.234` eksidir, `10-20`, `250-A`, `-5-` geçersizdir (K3 eki);
  boş yerine yazılan tek tire (`-`, `₺ -`) `bos` döner; `inf`, `NaN`, `1e400` geçersizdir.

## Sürüm notları

### 2.4.0 (27 Aralık 2026): karışık sütun satır atlatmaz, iki katlı başlık söylenir

Kapanış yarışında 1.1.0'ın doğru okuyup 2.3.0'ın yanlış okuduğu girdilerin nedenleri. Yeni: `baslikBul` / `baslik_bul`, uyarı `baslik-iki-katli`.

- **Karışık sütun:** türün payı, bakılan hücre düşülünce %80'in altındaysa (düz sayı ve harfli kod) sütun tür kanıtı sayılmaz: sonu kısa satır
  doldurulur ve sayılır. Eşik %90 olunca kaymış satırların %27'si içeri giriyordu, %80'de sınır (%20) tutuyor.
- **Beklenmeyen tek değer:** sayı ya da tarih sütunundaki aykırı hücre, satırın hücreleri araya boşluk konarak öteki sütunlara oturmuyorsa kayma
  değildir (`MAT870;0000000830;04.04.2025`: tarih yerinde). Kod, hiç kod taşımayan metin sütununa oturmaz.
- **İki katlı metin başlık:** `Sevk;;Tutar;` altında dolu ve yinelenmeyen adlar varsa adlar alt satırdandır; `baslik-iki-katli` ile söylenir.
- **Bilinen sınır:** üst satırın yalnız son sütunu adsızsa üst satır başlık kalır, uyarı çıkar.

### 2.3.0 (27 Aralık 2026): başlık en geniş tutarlı bloktan

Rövanşta 1.1.0'ın doğru okuyup 2.2.0'ın yanlış okuduğu dokuz girdinin nedenleri. API değişmedi.

- **Başlık:** `Şirket;1000` gibi bilgi satırları tablo satırından çok olduğunda başlık sanılıyordu. Ölçü artık en sık değil, art arda iki
  satırda tutan en geniş blok. Sayı taşıyan bilgi satırının altındaki iki sütunlu liste de bulunur.
- **Uzun kod:** 12 ve daha çok haneli, sıfırla başlayan kod (`000000000000024456`) sayı kanıtı değildir; sağlam kısa satırı düşürmez.
- **Ayraç:** tutar sütunundaki virgül ondalıktır; açıklama sütunundaki virgüller bunu değiştirmez.
- **Bellek (JS):** 200.000 satırda en çok 485 → 302 MB (tek okuma); kazanç tırnaksız hücrenin tek parça alınmasından.
- **Bilinen sınır:** tek sütunlu listede rapor adı ve virgüllü açıklama ayırt edilemez; iki sütunu da metin olan listenin üstündeki bilgi satırı başlık sanılır.

### 2.2.0 (27 Aralık 2026): kaç satırın eksik olduğu söylenir

Eski/yeni sürüm yarışının ve altıncı turun (6-03) bıraktığı eksikler. Dönüşe yalnız alan eklendi, silinen ve adı değişen yok.

- **Yutulan satır sayısı:** tırnağın hücre içinde bıraktığı dosya satırları sayılır: atlanan satırda ve `alan-sayisi`, `cok-satirli-hucre`
  uyarılarında `yutulan`, `ozet.yutulan` (yalnız varsa). Eksik satır = `atlanan` + `yutulan`. Uyarı "1 satır" derken 12 satır eksikti.
- **Satır sonunda açılan tırnak:** `…;"` ile biten iki satır arasındaki satırlar sessizce yutuluyordu: denetim kırpılmamış hücreye bakar.
  `alanSayisiDenetle`'ye kırpılmış satır veren çağıran dördüncü bağımsız değişkende (`ham`) kırpılmamışını da verir; `satirlariOku` çıktısını
  doğrudan veren için bir şey değişmez.
- **Ayraç uyarısı:** öteki ayraç seçilen tablonun tam başlığında hiç geçmiyorsa (adresteki virgüller) `ayrac-belirsiz` çıkmaz.
- **Başlık:** dar tablonun üstündeki bilgi satırı (`Şirket;1000`, `Dönem;01.11.2026;30.11.2026`) başlık sanılmaz; kanıt altındaki sütunun türüdür.
  Adsız sütunu olan başlık (`Item,` altında `C,1`) artık yerinde kalır; ilk veri satırı başlık yapılıyordu.

### 2.1.0 (27 Aralık 2026): yıkıcı işlemin güvenliği okuyucuya bağlanmaz

İkinci denetim (ortak-sablon-4-01…05) `yazmaEngeli` dolu olmadığı hâlde kayıt kapandığını gösterdi; 2.0.0 hiçbir projeye dağıtılmadı.

- **`kapanacaklar`, `kapanacakMetni`:** listede olmayanı kapatan akış için okuyucudan bağımsız ikinci kapı (yukarıda).
- **Yutulan satır (4-01):** denetim `alanSayisiDenetle`'dedir (`satirlariOku` yolunda da çalışır), bir ve iki sütunlu tabloda ve kısa satırda da tanır,
  sütun türüne ve ilk sütunun yazımına bakar; gerçek notlarda yanlış alarm %21,9'dan %1,2'ye indi. `yazmaEngeli` satırların hepsini listeler.
- **Fazla alan, boş son hücre (4-02):** `kayma-supheli` uyarısı ve `yazmaEngeli` nedeni.
- **Ayraç (4-05):** tek bozuk satır, sondaki hücreleri boş küçük tabloyu virgülle böldürmüyor (600 dosyada 28 → 0).

### 2.0.0 (27 Aralık 2026): sonda eksik alan satırı düşürmez

Bağımsız denetim (ortak-sablon-3-01…05) 1.2.0'ın sağlam satırları attığını gösterdi; 1.2.0 hiçbir projeye dağıtılmadı.

- **Davranış (1.1.0'dan geçene):** `tabloOku` artık satır düşürebilir (fazla alan, ortadan düşmüş alan) ve iki yeni hata verir
  (`kapanmayan-tirnak`, `baslik-uyusmuyor`). Çağıran `uyarilar`, `atlananlar`, `doldurulanlar`, `onayGerekir` alanlarını göstermek zorundadır.
- **Sonda eksik alan** boş hücreyle doldurulur (`doldurulanlar`, `alan-dolduruldu`); çoğu kısaysa ret yerine `onayGerekir`. Türü uymayan kısa
  satır atlanır. `NULL`, `N/A`, `yok`, `-` tür kanıtı sayılmaz.
- **`yazmaEngeli`**: tam liste yazan akışlar için tek kapı.
- **Ayraç:** orta alanda açılan ve kapanmayan tırnak virgülü kazandırmıyor; boş son hücreleri yazılmamış, seyrek ve tek sütunlu dosyalar doğru.
- **Başlık:** `baslikHucreleri`, `baslikVar`. Birleşmiş iki satır başlık sanılmaz.
- **Metinler** kipsiz ve iki dilde (`HATA_METINLERI_EN`, `kodMetni`, `uyariMetni(u, 'en')`).
- `alanSayisiDenetle` dönüşü değişti: `uyari` yerine `uyarilar`, ek olarak `doldurulanlar`, `onayGerekir`; `yon: 'eksik'` hatası kalktı.

### 1.2.0 (27 Aralık 2026): bozuk dosya sessizce okunmaz

Zor veri turunun bulguları (kiyas-sentetik-2-01, excel-araclari-2-02 ve 2-03, is-uygulamalari-2-2-01; ortak kural K4):

- **Ayraç:** virgüllü rapor adı ve dip satırı olan noktalı virgüllü rapor virgülle bölünüyordu (5 sütun yerine 2). Puan artık
  uyan satırlardaki ayraç sayısına ve tutarlılığa bakar, üst ve dip satırlar oylanmaz, sayı hücresindeki virgül ondalıktır.
  Yakın aday `ayrac-belirsiz` uyarısıdır. Yeni: `ayracSec`.
- **Alan sayısı:** fazla alanlı satır sütun ekleyip ("Sütun C") öteki sütunları kaydırıyordu. Artık atlanır, sayılır ve
  hücreleriyle döner; çoğunluk tutmuyorsa `baslik-uyusmuyor`. Yeni: `alanSayisiDenetle`, `tabloOku` sonucunda `uyarilar`, `ozet`.
  **Davranış değişikliği:** başlığında olmayan sütunu bütün satırlarında taşıyan dosya (`Ad;Soyad` + `Ali;Kaya;fazla`) artık
  hata verir (1.1.0 "Sütun C" ekleyip okuyordu). Başlıkta boş hücre varsa (`Ad;Soyad;`) adsız sütun eskisi gibi korunur.
  (Sondaki alanı eksik satır 1.2.0'da atlanıyordu; 2.0.0 bunu geri aldı.)
- **Tırnak:** dosya sonuna kadar kapanmayan tırnak `kapanmayan-tirnak` hatasıdır (`tabloOku`, `satirlariOku`); çok satırlı hücre
  geçerlidir. `csvAyristir` ve `satirlaraAyir` eski dönüşleriyle durur.
- **Başlıksız dosya:** bütün hücreleri sayı ya da tarih olan ilk satır başlık yapılmaz (`baslik-yok-gibi`, `baslikSatiri: 0`).
- **Kodlama:** BOM'suz yarım UTF-8 artık Windows-1254 diye okunmaz (`kodlama` hatası); başka kod sayfası izi `kodlama-supheli`.
- İki eş 2.000 rastgele CSV'de aynı sonucu verir (CI'da koşar); 622 sağlam CSV'de 1.1.0 ile çıktı birebir aynıdır.

Kopyayı güncelleyen proje yukarıdaki 2.0.0 notuna uyar; `satirlaraAyir` kullanan proje `satirlariOku` + `alanSayisiDenetle`'ye geçer.
