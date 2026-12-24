<!-- bolum: Ürün ve iş mantığı -->
### Kurumun kendi ekipman kodu "eklendi" denip kayboluyordu
**Etiket:** proje=ariza-defteri · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Arıza Defteri › Tanımlar (24 Aralık 2026)
**Ne oldu:** FL-01, RT-01 gibi kodlar kabul ediliyor ama listede görünmüyordu; o ekipmana arıza açılamıyordu.
**Kök neden:** Okuma yolu demo kodlarının kalıbını arıyordu, yazma yolu aramıyordu.
**Nasıl yakalandı:** Demo verisi olmadan, sahadaki kodlarla kurulum denenince.
**Düzeltme:** Yazma ve okuma aynı kuralı kullanır; kaybolanlar güncellemeden sonra görünür.
**Kural:** Kurum kipi demo verisiyle değil, başka kalıpta kodlarla denenir. Kabul edilen kayıt okunarak doğrulanır.
**Koruma:** `ariza-defteri` tests/kuruma-hazir.test.js.
**Türdeş:** Nabız ve Zimmet'te kod kalıbı aynı turda gevşetildi.
**Anahtar:** ekipman kodu, kalıp, demo, kurum verisi
