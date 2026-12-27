<!-- bolum: Ürün ve iş mantığı -->
### Vardiya sınırını aşan planlı bakımda özetin planlı süresi /v1/uretim ile tutmadı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** ariza-defteri, src/cekirdek/analiz.js (planliSure), server/toplu.js (gercekUretimTamamla)
**Ne oldu:** 12:00-22:00 arası 600 dakikalık bakımda özet planlı süreyi 20.430 yerine 20.550 dk gösterdi (120 dk fazla); /v1/uretim satırlarının toplamı doğruydu. Kullanılabilirlik ve MTBF'nin paydası aynı kadar şişti.
**Kök neden:** Aynı sayı iki ayrı yerde hesaplanıyordu: özet bakımın bütün süresini başladığı vardiyaya yazıp sıfırda kesiyor, /v1/uretim vardiyayla kesişimi alıyordu. Yorum ve belge "ikisi aynıdır" diyordu ama ortak kod yoktu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 08-16/16-24/00-08 takvimiyle elle hesap ve dakika ızgarasında bakım ile vardiya kesişimi.
**Düzeltme:** ariza-defteri #77: `bakimDakikasi` tek işlev; özet ve /v1/uretim ikisi de onu çağırır. İkinci tur: dönemden önce başlayan (tek gün 330 dk fazlaydı), başka vardiyada başlayan ve çakışan bakım da doğru düşülür.
**Kural:** "Aynıdır" denen iki sayı aynı işlevden gelir; iki ayrı hesap bir yorumla eşit tutulmaz. Vardiyaya düşen süre, kaydın başladığı vardiyaya değil kesişime göre dağıtılır.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (CI: test.yml, `npm test`): 08:00-18:00, 12:00-22:00 ve 15:00-17:00 bakımlarında özet = elle hesap = /v1/uretim vardiya toplamı. Rastgele 48 bakımda dakika dakika sayımla 240 karşılaştırma. ortak: yok: hesap projeye özgü (Nabız aynı vardiya dosyasını kullanır, bakılmadı).
**Türdeş:** Duruş dakikası zaten kesişimle dağıtılıyor (planliSure durusDk, gercekUretimTamamla); bakım tek ayrıksı yerdi. Örnek veri üreticisinin kendi /v1/uretim satırları ayrıca denenmedi.
**Anahtar:** planlı süre, planlı bakım, vardiya sınırı, kesişim, /v1/uretim, iki ayrı hesap
