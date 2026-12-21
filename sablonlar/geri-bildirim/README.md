# Geri bildirim ver (ağ isteği göndermeyen ortak düğme)

Arayüzü olan her projede kullanıcı görüşünü iletebilmeli (Aralık 2026 kararı). Üç yol var:

| Proje türü | Yol |
|---|---|
| Ölçülen web projesi (resmî demo) | Ortak ölçüm düğmesi `olcum.ysfdurak.com/olcum.js` |
| "Veri cihazdan çıkmaz" sözü olan web projesi, kurum kurulumu | Bu şablon: `geri-bildirim.js` |
| Masaüstü (Windows) | Yardım menüsünde "Geri bildirim ver": aynı e-posta/GitHub bağlantısı, ayar dosyasında kurum adresi |

## Kullanım

`geri-bildirim.js`'i projeye kopyala (kütüphane klasörüne değil; `tara.py` kopyayı şablonla karşılaştırır) ve sayfaya ekle:

```html
<script src="geri-bildirim.js" defer data-proje="Kıyas" data-depo="ysfdurak/kiyas" data-surum="1.2.0"></script>
```

Betik derlemede sayfaya gömülüyorsa (tek dosya) ayarlar `<meta name="geri-bildirim" data-proje="…">` etiketine yazılır.

CSP'de ek izin gerekmez (`script-src 'self'` yeter; stil gölge DOM'a CSSOM ile verilir). Hiçbir istek göndermez.

| Ayar | Anlamı |
|---|---|
| `data-proje` | Görünen ad: e-posta konusu, GitHub başlığı |
| `data-depo` | `sahip/ad`; boşsa GitHub düğmesi çıkmaz |
| `data-surum` | E-posta gövdesine yazılan sürüm |
| `data-adres` | **Kurum kurulumu:** kendi adresiniz. Yazılınca GitHub düğmesi ve geliştirici adresi gizlenir |
| `data-kapali` | Kurum geri bildirimi kapatmak isterse: hiçbir şey görünmez |
| `data-dugme="yok"` | Düğme yok; uygulama kendi düğmesinden `window.geriBildirim.ac()` çağırır |
| `data-dil` | `tr`/`en`; yoksa `<html lang>` izlenir |
| `data-konum="sol"`, `data-renk` | Yerleşim ve renk |

Masaüstü sarmalayıcı (Electron) kurum ayarını kendi ayar dosyasından okuyup `window.geriBildirim.ayarla({ adres })` ya da `ayarla({ kapali: true })` çağırır.

**Yer tutucu (üst çubuğu olan her proje):** çubukta düğmenin duracağı yere boş bir kutu koy ve CSS'le yerini ayır:

```html
<header>… <nav>… <button>English</button><span data-geri-bildirim-yer></span></nav></header>
```
```css
[data-geri-bildirim-yer] { display: inline-flex; width: 40px; height: 40px; flex: none; }
```

Düğme ölçüm beklemeden simge olarak oraya girer; açılışta hiçbir öğe kaymaz. Aynı ad ortak ölçüm düğmesinde (`olcum.js`) de geçerlidir.
Yer tutucu her ekran genişliğinde görünür olmalı (telefonda gizlenen menünün içine koyma). Kurum geri bildirimi kapatırsa kutu boş kalır.

Yer tutucu yoksa düğme sayfa açıldıktan sonra yer arar: önce üst çubukta (`header` ya da kısa `nav`) son düğmenin yanına girer, telefonda
yalnız simge olur; çubukta yer yoksa sayfanın sonuna iner. Yalnız kaydırılmayan ekranda köşede durur ve alt gezinme çubuğunun üstünde kalır.
Çubuğa sonradan girmek yanındakileri kaydırır (20 Aralık 2026: Zimmet, Emanet, Termin); ortak ekran testinin `kayma` bölümü bunu bulgu sayar.

Varsayılan adres Türkçede `iletisim@ysfdurak.com`, İngilizcede `contact@ysfdurak.com` (kurum adresi boşsa).

## Korumalar

- `test_geri_bildirim.py` (gerçek Chromium, `site-kontrolu.yml`): sıkı CSP altında görünür, ad sözlük kanonuyla aynı,
  dış istek yok, iki dil, kurum adresi, kapatma, Escape ve odak, alt gezinme çubuğunu örtmeme, yer tutucuda kayma olmaması.
- Ortak ekran testi `kayma` bölümü (`sablonlar/ekran-testleri`): düğme üst çubuğa yer tutucusuz girerse projede PR kırmızı.
- `tara.py` → `geri-bildirim-yolu`: arayüzü olan depoda hiçbir geri bildirim yolu yoksa bulgu; `kopya-sapma`: kopya şablondan ayrılırsa bulgu.
