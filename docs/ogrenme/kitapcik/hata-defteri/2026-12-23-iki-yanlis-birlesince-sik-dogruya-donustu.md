<!-- bolum: Belge ve içerik doğruluğu -->
### İki yanlış birleşince şık doğruya dönüştü
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi sınav soruları, `exb.js` (23 Aralık 2026, yayından önce)
**Ne oldu:** İki yanlış şıkkın farkları birleştirilerek yeni yanlış üretildi. "provided that regulators do not…" sorusunda çıkan "unless regulators…" doğru cevapla aynı anlamdaydı.
**Kök neden:** İki olumsuzluk birbirini götürdü. "Yanlış artı yanlış yine yanlıştır" varsayıldı.
**Nasıl yakalandı:** Üretilen şıklar uygulanmadan önce tek tek okundu: 48 taslağın beşi atıldı.
**Düzeltme:** O beş soruda eski şıklar korundu.
**Kural:** Birleştirerek üretilen her şık, doğru cevapla yan yana okunmadan yazılmaz.
**Koruma:** `docs/SORU_YAZMA_KURALLARI.md`, "Sayılı, kodlu ve kalıp soruları". Anlam eşitliği otomatik ölçülemediği için okuma adımı zorunlu.
**Türdeş:** Aynı yöntemle üretilen çeviri şıkları da okundu. Okuma ve konuşma şıkları metinle karşılaştırıldı, birden çok doğruya kapı açan iki şık değiştirildi.
**Anahtar:** çeldirici, çift olumsuz, unless, provided that, bileşik şık, ikinci doğru
