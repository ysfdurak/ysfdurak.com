<!-- bolum: Arayüz -->
### Uzun rozet yalnız geniş yazı tipinde satırı taşırıyordu (Kalkan)
**Etiket:** proje=kalkan · tarih=2026-12-30 · ciddiyet=dusuk · bulan=claude · uygulanir=vps
**Nerede:** kalkan `web/style.css` `.rozet`; DÖF listesi, pano ve risk ekranı
**Ne oldu:** 360 px telefonda, yazı %125 iken "Kapandı · 30. gün fotoğrafı bekleniyor" rozeti sayfayı 35 px yana taşırıyordu.
**Kök neden:** Rozet `white-space: nowrap`. Kısa durum adları için yazılmıştı, sonradan uzun ek metin aldı. Taşma yalnız geniş yedek yazı tipinde (DejaVu) çıktığı için dar yazı tipli bilgisayarda görünmüyordu.
**Nasıl yakalandı:** Gece ajanı buldu ama "düşük" yazdığı ve sabah kontrolü ortadan başladığı için bildirilmedi.
**Düzeltme:** kalkan #84: liste satırındaki rozet alt satıra kırılır; tablo aynı kalır.
**Kural:** Tek satırda tutulan rozet, uzun metin alabiliyorsa dar ekranda kırılır. Taşma yerelde çıkmıyorsa geniş yazı tipiyle yeniden denenir.
**Koruma:** kalkan `tests/tarayici/telefon_yazi_test.py` (360 px, %125, geniş yazı tipi). ortak: `ajan.py` telefon taşmasını "orta" yazar ve taşan öğenin adını verir.
**Türdeş:** Zimmet, Nabız ve Arıza Defteri aynı koşulda denendi, taşma yok. Emanet gece ajanında temiz.
**Anahtar:** rozet, nowrap, yatay taşma, 360 px, %125 yazı, yedek yazı tipi, DejaVu
