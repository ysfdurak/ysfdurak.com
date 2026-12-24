<!-- bolum: Ürün ve iş mantığı -->
### Toplama sırası rastgele geziyordu, ürün kodu yoktu
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sentetik-veri-atolyesi, toplama_gorevi (iki bölge) (24 Aralık 2026)
**Ne oldu:** Aynı siparişin satırları koridorlar arasında rastgele gidip geliyordu (geri dönüş %49). Üründen iz yoktu, yalnız kategori vardı; ABC, raf yerleşimi ve rota alıştırması yapılamıyordu.
**Kök neden:** Lokasyon her satırda bağımsız rastgele çekiliyordu; arkasında ürün ve yerleşim modeli yoktu.
**Nasıl yakalandı:** Alan uzmanı bakışı: art arda iki satırın koridor farkı SQL ile ölçüldü.
**Düzeltme:** Depo başına 1.200 ürün, sabit ve tek raf adresi, az ürünün çok satır aldığı dağılım, `urun_kodu` sütunu (en sonda, eski sütun sırası bozulmaz); sipariş satırları koridor sırasında. 0.8.0.
**Kural:** Birbirine bağlı sütunlar (ürün, kategori, adres) ayrı ayrı rastgele çekilmez; önce varlık kurulur, satır ona bakar.
**Koruma:** `tests/depo-mola-rota.test.mjs`; ayrıca uygulamanın Doğrulama ekranında iki yeni kontrol
**Türdeş:** Depo senaryosunun iki bölgesi. Kadro tablolarının 0.7.2 ile aynı kaldığı `tests/hdk-personel.test.mjs` ile korunur.
**Anahtar:** rota, koridor, SKU, ABC, raf yerleşimi, Zipf
