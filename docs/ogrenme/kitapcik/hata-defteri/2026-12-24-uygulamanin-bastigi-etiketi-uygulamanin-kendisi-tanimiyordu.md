<!-- bolum: Ürün ve iş mantığı -->
### Uygulamanın bastığı etiketi uygulamanın kendisi tanımıyordu
**Etiket:** proje=zimmet,nabiz · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Zimmet kiosk ve sayım; Nabız ekipman kartı (24 Aralık 2026)
**Ne oldu:** Zimmet etiketinde adres yazıyor, okutma alanı çıplak kod bekliyordu: sayımda "tanınmadı". Nabız'da FL-003 gibi kodların kartı ve QR'ı açılmıyordu.
**Kök neden:** Etiket basma ile okuma ayrı ayrı test edilmiş, basılan etiketin içeriği okuma alanına hiç verilmemişti. Kod kuralı birkaç yerde farklı yazılmıştı.
**Nasıl yakalandı:** Basılan QR'ın gerçek içeriği okuyucu gibi yazdırılınca.
**Düzeltme:** Kod adresten ayrılır (klavye dili farklı okuyucuda da). Kod kuralı tek yerde.
**Kural:** Üretilen her çıktı (etiket, dosya, bağlantı) uygulamanın kendi girişine geri verilerek denenir.
**Koruma:** `zimmet` tests/buyume.test.js ve tarayıcı duman testi; `nabiz` tests/kuruma-hazir.test.js.
**Türdeş:** Arıza Defteri kodları aynı turda düzeltildi. Kalkan da QR üretiyor; basılan içerik geri okutularak denenmedi.
**Anahtar:** QR, etiket, okuyucu, kiosk, kod kuralı
