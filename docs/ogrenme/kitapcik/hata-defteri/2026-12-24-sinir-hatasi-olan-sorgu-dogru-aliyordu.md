<!-- bolum: Ürün ve iş mantığı -->
### Sınır hatası olan sorgu "Doğru" alıyordu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `dialect.js` › `varyantFail` (gizli kopya yalnız satır siliyordu) (24 Aralık 2026)
**Ne oldu:** Soru "500 TL ve üzeri" derken `price > 500` yazan yanlış cevap "Doğru! +10 XP" aldı.
**Kök neden:** Veride tam sınırda satır yoktu ve gizli kopya yalnız satır siliyor, sınıra satır koymuyordu. 19 Aralık'ta üç görev için veri elle düzeltilmişti; aynı türden öteki görevler taranmadı.
**Nasıl yakalandı:** Çözümdeki işareti bir kaydırıp (`>=` → `>`) cevap gibi göndererek; sonra gerçek ekranda.
**Düzeltme:** `sinir-senaryolari.js`: her görev için sınırın üstüne satır koyan küçük veri değişikliği (106 görev, 120 karşılaştırma), `sinir_uret.js` üretir. `sinirFail` yalnız iki şart birden tutarsa reddeder: o kopyada çözümden farklı **ve** kaydırılmış çözümle birebir aynı.
**Kural:** Denetime "yanlış cevabın bir kaydırılmış hâli" eklenir ve bütün görevlere üreteçle uygulanır; tek tek veri düzeltmek yetmez. Aynı CASE hem SELECT'te hem GROUP BY'da ise iki yer birlikte kaydırılır, yoksa ölçüm yapay hata sayar (bulgudaki 70 görevin 7'si böyleydi).
**Koruma:** `kesit-sql` araclar/denetim/sinir_denetle.js (sql-kontrol.yml), `tests/tarayici_on_test.py` 6. adım
**Türdeş:** Tarih sınırı: aynı hata var, düzeltilmedi (rapora yazıldı). Kesit Python: KPY-01 ile kayıtlı, bu işin dışında. Kesit Excel'e bakılmadı.
**Anahtar:** sınır, büyük eşit, gizli varyant, yanlış cevap doğru, metamorfik test
