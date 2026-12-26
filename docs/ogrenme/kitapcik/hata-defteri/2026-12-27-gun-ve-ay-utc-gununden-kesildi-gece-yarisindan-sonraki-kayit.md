<!-- bolum: Ürün ve iş mantığı -->
### Gün ve ay UTC gününden kesildi: gece yarısından sonraki kayıt önceki güne ve aya yazıldı
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=ajan · uygulanir=hepsi
**Nerede:** İvme (dönem raporu), Emanet (tesis kartındaki son 90 gün sayısı), İngilizce Atölyesi (aralıklı tekrar, günün deyimi)
**Ne oldu:** Üç projede dört bulgu. İvme'de Türkiye saatiyle ayın ilk günü 00:00-03:00 arasındaki öneri ve kazanç onayı önceki aya, yıl başında önceki yıla yazıldı. Emanet'te "son 90 gün yerinde çağrı" sayısı UTC gününü kullandı. İngilizce Atölyesi'nde aralıklı tekrar "geçen gün"ü UTC takvim günüyle saydı: 02:50 ile 03:10 arasındaki 20 dakikalık ara bir gün sayıldı, sonraki tekrar 3 yerine 7 güne gitti; günün deyimi gece yarısı değil 03:00'te değişti.
**Kök neden:** Gün ve ay, zaman damgasının UTC yazımından kesildi (`toISOString().slice(0, 10)`, `getUTCMonth()`, SQLite `date('now')`). Sunucu UTC çalışır, Türkiye UTC+3'tür. Var olan `utc-gun` kuralı yalnız `new Date().toISOString().slice(0, 10)` yazımını arıyordu ve düşük önemde olduğu için PR'ı durdurmuyordu.
**Nasıl yakalandı:** 27 Aralık 2026 zor veri turu: her bulguyu bir test ajanı buldu, ayrı bir denetim ajanı taze klonda yeniden üretti (74 doğrulanmış bulgu). Girdi: UTC 21:30 (Türkiye 00:30) damgalı tek kayıt ve 100.000 kayıtlık veri.
**Düzeltme:** proje düzeltmeleri ayrı PR'larda, 27 Aralık 2026 zor veri turu. Ortak tarafta `utc-gun` kuralı genişledi ve orta oldu.
**Kural:** Gün, ay ve dönem sınırı Türkiye saatiyledir: sunucuda Europe/Istanbul, yalnız tarayıcıda çalışan uygulamada cihazın yerel günü. Her düzeltmenin testi UTC 20:30 ve 21:30 damgalı iki kayıt taşır. Tam metin: `docs/KONTROL_LISTESI.md` → "Kural: zor veri" K1.
**Koruma:** `araclar/guvenlik/tara.py` → `utc-gun` (her projenin PR'ında `portfoy-kurallari.yml` ile; `araclar/guvenlik/test_tara.py` → `ZorVeri`). Davranış girdisi: `sablonlar/zor-veri/zaman-damgalari.csv`.
**Türdeş:** Kural bütün portföyde koşuldu: 12 depoda 36 eski bulgu (kesit-sql 10, emanet 4, pusula-is-takip 4, termin-olasiligi 4, destek-merkezi 3); düzeltilmedi, proje PR'larına bırakıldı. Kuralın göremediği: değişkene alınıp sonra kesilen tarih, birden çok satıra yayılan SQL.
**Anahtar:** UTC, gün sınırı, ay sonu, dönem raporu, toISOString, getUTCMonth, date('now'), CURRENT_DATE, Europe/Istanbul, seri, aralıklı tekrar
