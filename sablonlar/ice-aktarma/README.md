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
| Ayraç | `ayracSec(metin)`, `ayracBul(metin)` | `; \t , \|` içinden bütün tablo için bir kez, tırnak dışında sayarak; `sep=;` bildirimi; tek sütundaki "1,5" ayraç sayılmaz, `2024,2025` ve `1,2,3` sütundur. Üstteki rapor adı ve alttaki dip satırı oylanmaz; başka ayraçla okununca sayı hücresinde kalan virgül ondalıktır. `ayracSec` seçimi gerekçesiyle döner: `{ayrac, kesin, diger?, ust, alt, adaylar}` |
| Ham satırlar | `satirlariOku(metin, {ayrac})`, `satirlaraAyir(metin)` | `{satirlar, ayrac, uyarilar}`; kapanmayan tırnakta `kapanmayan-tirnak` hatası. Ters bölüyle kaçırılmış ayraç (`Tanzania\, United…`) satır genişliğini düzeltiyorsa tanınır ve `ters-bolu-kacis` uyarısı çıkar. Başlığı kendi kuralıyla bulan proje (Kıyas, Otopano, ShiftFlow) bunu kullanır. `satirlaraAyir` eski dönüşüyle (`{satirlar, ayrac}`, Python'da ikili) ve sessiz haliyle durur; yeni kod `satirlariOku` çağırır |
| Alan sayısı (K4) | `alanSayisiDenetle(satirlar, baslikIndeksi)` | Başlıkla tutmayan satır kaydırılmaz: `{genislik, atlananlar: [{satir, neden, alan, beklenen, hucreler}], uyari}`. Veri satırlarının yarısından çoğu tutmuyorsa `baslik-uyusmuyor` hatası |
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
// t.ozet: { veri: 40, okunan: 37, atlanan: 3 }   okunan + atlanan = veri (her zaman)
// t.eksik: bulunamayan alanlar; t.eslenmeyenler: hiçbir alana gitmeyen sütunlar (kullanıcıya gösterilir)
```

Seçenekler: `ayrac`, `alanlar`, `baslikSatiri` (Excel satır no), `enCokSatir` (100 000), `enCokBayt` (50 MB),
`enUzunHucre` (32 767), `ornekDenetimi` (açık), `bosBaslik` (`'Sütun {harf}'`). Sınır aşılınca kesip almaz, hata verir.

### Hatalar ve nedenler

`IceAktarmaHatasi` (`kod`, `ayrinti`): `bos`, `xlsx`, `xls`, `metin-degil`, `kodlama`, `bayt-siniri` ve `satir-siniri`
(`ayrinti: {sinir, bulunan}`), `baslik-yok`, `kapanmayan-tirnak` (`{satir, dosyaSatiri}`: kayıt numarası ve tırnağın açıldığı
fiziksel satır), `baslik-uyusmuyor` (`{beklenen, bulunan, sayi, veri, yon}`). Atlanan satır nedeni: `bos-satir`, `ornek`,
`uzun-hucre`, `alan-fazla`, `alan-eksik` (son ikisi `alan`, `beklenen` ve ham `hucreler` ile). Türkçe varsayılan metinler
`HATA_METINLERI`'nde; proje kodu kendi i18n anahtarına çevirir.

### Uyarılar (1.2.0)

`tabloOku` ve `satirlariOku` dosyayı okur ama sessiz kalmaz: `uyarilar` listesi boş değilse arayüz **her birini gösterir**
(`uyariMetni(u)` Türkçe varsayılan metni verir; proje `u.kod` ile kendi diline çevirebilir).

| `kod` | Ne zaman | Alanlar |
|---|---|---|
| `alan-sayisi` | Alan sayısı başlıkla tutmayan satırlar atlandı; toplamlar eksik olabilir | `sayi`, `fazla`, `eksik`, `ilk` (Excel satırı), `beklenen`, `veri` |
| `ayrac-belirsiz` | İkinci bir ayraç da dosyayı tutarlı bölüyor; kullanıcı ayracı elle seçebilmeli (`ayrac` seçeneği) | `ayrac`, `diger`, `adaylar` |
| `baslik-yok-gibi` | İlk dolu satırın bütün hücreleri sayı ya da tarih: başlık yapılmadı, sütunlar numaralandı (`baslikSatiri: 0`). Başlık gerçekten oysa `baslikSatiri` seçeneğiyle verilir | `satir` |
| `kodlama-supheli` | Dosya Windows-1254 diye okundu ama başka kod sayfası izi var; harfler bozuk olabilir | `neden` |
| `ters-bolu-kacis` | Ters bölüyle yazılmış ayraç hücre içi sayıldı | `sayi` |
| `cok-satirli-hucre` | Çok satırlı bir hücrede bir satır dolusu ayraç var: yanlış yerdeki tırnak çifti satır yutmuş olabilir | `sayi`, `ilk` |

Kural (K4): alan sayısı tutmayan satır **kaydırılmaz ve alınmaz**; `atlananlar`'da hücreleriyle döner ki kullanıcı görebilsin.
Satırların yarısından çoğu tutmuyorsa satır atılmaz, dosya `baslik-uyusmuyor` hatasıyla reddedilir. Tırnak içindeki satır sonu,
ayraç ve `""` geçerlidir (RFC 4180); yalnız dosya sonuna kadar kapanmayan tırnak hatadır.

**Bilinen sınır:** başlıksız dosya yalnız ilk satırı tümüyle sayı ya da tarihse tanınır; ilk satırında metin olan başlıksız
dosyada (`K0000;Parça 0;IZM;1`) o satır yine başlık olur. Kodlama kuşkusu sezgiseldir: Orta Avrupa (1250) gibi 1254'e çok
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
- `₺`, `TL`, `$`, `€` atılır; `%15` 15 döner ve `yuzde: true`; `(1.234)` eksidir; `inf`, `NaN`, `1e400` geçersizdir.

## Sürüm notları

### 1.2.0 (27 Aralık 2026): bozuk dosya sessizce okunmaz

Zor veri turunun bulguları (kiyas-sentetik-2-01, excel-araclari-2-02 ve 2-03, is-uygulamalari-2-2-01; ortak kural K4):

- **Ayraç:** virgüllü rapor adı ve dip satırı olan noktalı virgüllü rapor virgülle bölünüyordu (5 sütun yerine 2). Puan artık
  uyan satırlardaki ayraç sayısına ve tutarlılığa bakar, üst ve dip satırlar oylanmaz, sayı hücresindeki virgül ondalıktır.
  Yakın aday `ayrac-belirsiz` uyarısıdır. Yeni: `ayracSec`.
- **Alan sayısı:** fazla alanlı satır sütun ekleyip ("Sütun C") öteki sütunları kaydırıyordu. Artık atlanır, sayılır ve
  hücreleriyle döner; çoğunluk tutmuyorsa `baslik-uyusmuyor`. Yeni: `alanSayisiDenetle`, `tabloOku` sonucunda `uyarilar`, `ozet`.
  **Davranış değişikliği:** başlığında olmayan sütunu bütün satırlarında taşıyan dosya (`Ad;Soyad` + `Ali;Kaya;fazla`) artık
  hata verir (1.1.0 "Sütun C" ekleyip okuyordu). Başlıkta boş hücre varsa (`Ad;Soyad;`) adsız sütun eskisi gibi korunur.
  Sondaki alanı eksik satır da artık boş hücreyle doldurulmaz, atlanır.
- **Tırnak:** dosya sonuna kadar kapanmayan tırnak `kapanmayan-tirnak` hatasıdır (`tabloOku`, `satirlariOku`); çok satırlı hücre
  geçerlidir. `csvAyristir` ve `satirlaraAyir` eski dönüşleriyle durur.
- **Başlıksız dosya:** bütün hücreleri sayı ya da tarih olan ilk satır başlık yapılmaz (`baslik-yok-gibi`, `baslikSatiri: 0`).
- **Kodlama:** BOM'suz yarım UTF-8 artık Windows-1254 diye okunmaz (`kodlama` hatası); başka kod sayfası izi `kodlama-supheli`.
- İki eş 2.000 rastgele CSV'de aynı sonucu verir (CI'da koşar); 622 sağlam CSV'de 1.1.0 ile çıktı birebir aynıdır.

Kopyayı güncelleyen proje: `esitle.sh` ile dosyayı yeniler, `tabloOku` sonucundaki `uyarilar`'ı ve `alan-fazla`/`alan-eksik`
nedenli `atlananlar`'ı ekranda gösterir, yeni iki hata kodunu (`kapanmayan-tirnak`, `baslik-uyusmuyor`) kendi i18n'ine ekler.
`satirlaraAyir` kullanan proje `satirlariOku` + `alanSayisiDenetle`'ye geçer.
