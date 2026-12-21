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

Önerilen: üst çubukta `<span data-geri-bildirim-yer></span>` bırakın ve CSS'te 40×40 yer ayırın; düğme ölçüm yapmadan oraya simge olarak girer, açılışta hiçbir şey kaymaz (sürüm 4 ve sonrası, 20 Aralık 2026).

Düğme içeriğin üstünde yüzmez: önce üst çubukta (`header` ya da kısa `nav`) son düğmenin yanına girer, telefonda yalnız simge olur;
çubukta yer yoksa sayfanın sonuna iner. Yalnız kaydırılmayan ekranda köşede durur ve alt gezinme çubuğunun üstünde kalır. Ayar gerekmez.

Varsayılan adres Türkçede `iletisim@ysfdurak.com`, İngilizcede `contact@ysfdurak.com` (kurum adresi boşsa).

## Korumalar

- `test_geri_bildirim.py` (gerçek Chromium, `site-kontrolu.yml`): sıkı CSP altında görünür, ad sözlük kanonuyla aynı,
  dış istek yok, iki dil, kurum adresi, kapatma, Escape ve odak, alt gezinme çubuğunu örtmeme.
- `tara.py` → `geri-bildirim-yolu`: arayüzü olan depoda hiçbir geri bildirim yolu yoksa bulgu; `kopya-sapma`: kopya şablondan ayrılırsa bulgu.
