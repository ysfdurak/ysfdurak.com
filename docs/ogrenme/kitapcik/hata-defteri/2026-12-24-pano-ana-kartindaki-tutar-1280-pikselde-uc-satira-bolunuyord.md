<!-- bolum: Arayüz -->
### Pano ana kartındaki tutar 1280 pikselde üç satıra bölünüyordu (sınıf adı çakışması)
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/style.css`, `.hero` ve `.kpi.hero` (24 Aralık 2026)
**Ne oldu:** "₺333,7 bin" 1280 pikselde "₺33 / 3,7 / bin" diye bölünüyordu.
**Kök neden:** Açılış sayfası için sonradan yazılan genel `.hero` kuralı (iki sütunlu düzen) aynı adı taşıyan pano kartına da uyuyordu; sayı kartın yarısına sıkışıyordu.
**Nasıl yakalandı:** Proje dokümanı için ekran görüntüsü çekilirken. Yazı büyüklüğü sanılıp küçültülseydi asıl neden kalırdı.
**Düzeltme:** Açılış sınıfı `.landing-hero` oldu.
**Kural:** Bir ekran için yazılan CSS sınıfı genel ad (`hero`, `card`, `panel`) taşımaz ya da o ekranın kutusuyla sınırlanır. Taşma görülünce önce hangi kuralın uyduğuna bakılır, sonra yazı küçültülür.
**Koruma:** `html/test/surum_ve_kart.js` (1280 ve 390, TR/EN, uzun tutarla)
**Türdeş:** Aynı testte telefonda Diğer ve Dışa aktar menüsünün ekrandan taştığı bulundu, düzeldi.
**Anahtar:** CSS, sınıf çakışması, hero, KPI kartı, satır bölünmesi
