<!-- bolum: Arayüz -->
### Listede en çok sorulan sütun ekranın dışında, telefonda sayılar süzgecin altında
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen `app/uygulama.tsx` (öneri listesi), `app/dashboard-page.tsx`, `app/globals.css` (24 Aralık 2026)
**Ne oldu:** 1280 pikselde "Sorumlu" ve "Bekleyen birim" sütunlarını görmek için yana kaydırmak gerekiyordu. Telefonda Durum panosu dört süzgeçle açılıyor, sayılar altta kalıyordu. Hediye ödülde "Teşekkür belgesi" iki kez yazıyordu.
**Kök neden:** Sütunlar tek tek eklenmiş, toplam genişlik 1280 pikselde ölçülmemişti. Ayrıca Tanınma ekranı için yazılan `.badge` kuralı genel sınıf adını kullandığı için bütün durum etiketlerini `display:flex` yapıp satıra yayıyordu. Hediyede ödülün değeri adının kendisidir; ad ve değer koşulsuz yan yana basılıyordu.
**Nasıl yakalandı:** Portföy denetiminde ekran görüntüsüyle; `.badge` çakışması düzeltme sırasında tablo ölçülürken.
**Düzeltme:** Durum ve sorumlu tek sütunda (iki sıralama düğmesi durur), uzun gecikme metni sarar. Telefonda süzgeçler "Filtreler" düğmesinde. `.badge` kuralı `.badges` altına alındı.
**Kural:** Tabloya sütun eklenince 1280 pikselde taşma ölçülür (scrollWidth ≤ clientWidth). Bir ekrana özel stil, genel sınıf adını kapsayıcısız kullanmaz.
**Koruma:** tests/ekran/kayma_testi.py (4. bölüm, TR ve EN)
**Türdeş:** Destek Merkezi: aynı sorun "Uyumsuz destekler" tablosunda ve telefon listelerinde vardı, DST-09 ile düzeltildi. Öteki tablolu uygulamalara bakılmadı.
**Anahtar:** tablo taşması, yatay kaydırma, 1280, sorumlu sütunu, süzgeç, telefon, badge, stil çakışması
