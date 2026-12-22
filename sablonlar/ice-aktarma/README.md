# İçe aktarma: ortak çatı paket 1

Türkçe Excel'den gelen CSV'yi ve Excel'den yapıştırılan metni okuyan, dışa aktarmayı geri okunur yazan tek kaynak
(`docs/YOL_HARITASI.md` "Ortak çatı", 19 Aralık 2026 kararı). Hata defterinde bu konudaki 7 tekrarın kuralı burada bir kez uygulanır.

- **Dosyalar:** `ice-aktarma.mjs` (tarayıcı ve Node, bağımlılık yok), `ice_aktarma.py` (yalnız standart kütüphane). İkisi aynı
  davranır ve aynı vaka dosyasıyla (`vakalar.json`) sınanır: `node --test sablonlar/ice-aktarma/ice-aktarma.test.mjs`,
  `python3 -m unittest sablonlar/ice-aktarma/test_ice_aktarma.py`. Sürüm iki dosyanın başında `SURUM`.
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
| Ayraç | `ayracBul(metin)` | `; \t , \|` içinden bütün tablo için bir kez; `sep=;` bildirimi; tek sütundaki "1,5" ayraç sayılmaz, `2024,2025` ve `1,2,3` sütundur |
| Ham satırlar | `satirlaraAyir(metin)` | `{satirlar, ayrac}`; ters bölüyle kaçırılmış ayraç (`Tanzania\, United…`) satır genişliğini düzeltiyorsa tanınır; başlığı kendi kuralıyla bulan proje (Kıyas, Otopano, ShiftFlow) bunu kullanır |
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
// t.atlananlar: [{ satir: 3, neden: 'ornek' }, { satir: 7, neden: 'bos-satir' }, { satir: 9, neden: 'uzun-hucre', sutun: 'Not' }]
// t.eksik: bulunamayan alanlar; t.eslenmeyenler: hiçbir alana gitmeyen sütunlar (kullanıcıya gösterilir)
```

Seçenekler: `ayrac`, `alanlar`, `baslikSatiri` (Excel satır no), `enCokSatir` (100 000), `enCokBayt` (50 MB),
`enUzunHucre` (32 767), `ornekDenetimi` (açık), `bosBaslik` (`'Sütun {harf}'`). Sınır aşılınca kesip almaz, hata verir.

### Hatalar ve nedenler

`IceAktarmaHatasi` (`kod`, `ayrinti`): `bos`, `xlsx`, `xls`, `metin-degil`, `kodlama`, `bayt-siniri` ve `satir-siniri`
(`ayrinti: {sinir, bulunan}`), `baslik-yok`. Atlanan satır nedeni: `bos-satir`, `ornek`, `uzun-hucre`. Türkçe varsayılan
metinler `HATA_METINLERI`'nde; proje kodu kendi i18n anahtarına çevirir.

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
- `₺`, `TL`, `$`, `€` atılır; `%15` 15 döner ve `yuzde: true`; `(1.234)` eksidir; `inf`, `NaN`, `1e400` geçersizdir.
