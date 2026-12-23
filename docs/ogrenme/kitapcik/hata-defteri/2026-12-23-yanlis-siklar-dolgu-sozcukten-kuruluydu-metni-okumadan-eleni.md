<!-- bolum: Ürün ve iş mantığı -->
### Yanlış şıklar dolgu sözcükten kuruluydu, metni okumadan eleniyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** `veri/konusma.js`, `veri/okuma.js`, `app.js` hikâyeleri (23 Aralık 2026)
**Ne oldu:** Boy ve biçim düzeltildiği hâlde oran %36'da kaldı. Yanlışlar "too expensive, a new job, money, a friend" gibi her soruya uyan sözcüklerdi; doğru şık ise metne özgüydü. Metni okumayan kişi en özgün duranı seçiyordu.
**Kök neden:** Yanlışlar metne bakılmadan, soru cümlesinden üretilmişti. Ölçüm "kaç" diyordu ama hangi sözcüğün ele verdiğini göstermiyordu.
**Nasıl yakalandı:** Biçimden tahmin %25 iken çözücünün %36 bilmesi, kaçağın sözcüklerde olduğunu gösterdi; sözcükler doğru ve yanlış şıklarda ayrı sayıldı.
**Düzeltme:** 257 sorunun yanlışları metinde geçen ama sorunun cevabı olmayan ayrıntılarla yeniden yazıldı (%36 → %31, %36 → %28, %33 → %26).
**Kural:** Metne dayalı soruda yanlış şık metnin kendi ayrıntısından yazılır.
**Koruma:** `tests/soru-denetimi.cjs` CI'da koşar: dolgu şıklı soru %1'i geçemez (ölçüm aracı `sablonlar/soru-denetimi/imza.cjs`). Yazım kuralı `docs/SORU_YAZMA_KURALLARI.md`.
**Türdeş:** On üç banka aynı ölçüyle tarandı. Kesit Python'da işaretlenen 85 soru okundu, yanlışları gerçek yanılgı olduğu için değişmedi; sınav bankasındaki 74 soru dil bilgisi seçenekleri (so, unless). Öbür bankalarda yok.
**Anahtar:** çeldirici, dolgu şık, imza sözcük, soru yazma, kör çözücü
