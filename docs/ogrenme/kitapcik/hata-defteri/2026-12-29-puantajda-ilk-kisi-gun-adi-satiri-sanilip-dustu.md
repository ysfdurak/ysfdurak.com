<!-- bolum: Ürün ve iş mantığı -->
### Puantajda ilk kişi gün adı satırı sanılıp sessizce düştü
**Etiket:** proje=kiyas · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kiyas `web/js/core.js` `weekdayRow` (#58 taslağı; yayına çıkmadı)
**Ne oldu:** Hücreleri P, S, M olan ilk kişi "Pazartesi, Salı" satırı sayılıp atlandı; 60 dosyanın 58'inde bir kişi eksildi, not çıkmadı.
**Kök neden:** Kısaltmaların günlere benzemesi yetti; takvim sırasıyla ilerleyip ilerlemediğine bakılmadı.
**Nasıl yakalandı:** Bağımsız denetim, vardiya kodlu puantajla satır sayısını dosyadakiyle karşılaştırdı.
**Düzeltme:** kiyas #58 (0.8.0): adlar takvim sırasıyla ilerlemeli ve en az beş gün sütunu olmalı. Atlanan her satır ekranda, Excel'de ve MCP'de yazılır; "Başlığın altındaki satır da kayıttır" seçeneği geri getirir.
**Kural:** Veriden satır atlayan her kural atladığını söyler; sınama, okunan satır sayısını dosyadakiyle karşılaştırır.
**Koruma:** kiyas `tests/ayni-ad-baslik-boyut.test.mjs` (CI). ortak: yok: başlık bulma kuralı bu projeye özgü.
**Türdeş:** Otopano ve ShiftFlow başlık altından satır atlamıyor mu diye bakılmadı.
**Anahtar:** puantaj, başlık satırı, gün adı, vardiya kodu, satır kaybı
