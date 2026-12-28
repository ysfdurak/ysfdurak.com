<!-- bolum: Ürün ve iş mantığı -->
### Sıfıra bölme hatası, sıfırı başka yerde eleyen geçerli sorguya da verildi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`sifirKoru`, `revPgTur`)
**Ne oldu:** Koruması JOIN koşulunda, CTE'de ya da OR'da olan geçerli bölme "division by zero" verdi (7 girdinin 5'i eskiden doğruydu). Ayrıca PostgreSQL'de `son - bas > INTERVAL '15 minutes'` tam 15 dakikayı da saydı (1195, doğrusu 1179).
**Kök neden:** SQLite'ın satırı hangi sırayla değerlendirdiği sunucununkiyle aynı değildir; denetim bölmeyi gördüğü her satırda hata verdi. Zaman farkı ise kesirli gün sayısıydı, 15 dakika satırdan satıra son basamakta oynuyordu.
**Nasıl yakalandı:** Yarışın rövanşı; beklenen değerler gerçek PostgreSQL 16.16'dan.
**Düzeltme:** kesit-sql #105: hata yalnız sunucunun o satırı değerlendireceği kesinse verilir, değilse boş değer ve kısa not. Fark tam saniyeye oturtulur, iki taraf saniye olarak karşılaştırılır.
**Kural:** Taklit motora eklenen her ret için "sunucu bu satıra gerçekten bakar mı" sorusu JOIN, WHERE, AND/OR, CASE, alt sorgu ve CTE'de ayrı ayrı sınanır; emin olunamıyorsa hata verilmez. Kesirli gün eşitlikle karşılaştırılmaz.
**Koruma:** kesit-sql `tests/gerileme-kumesi.cjs` (`progress-quality.yml`), "rovans" kümeleri; Oracle değerleri `oracle-denetim.yml` ile gerçek Oracle'da
**Türdeş:** PostgreSQL, SQL Server, Oracle ve BigQuery'de aynı kural; aralık BETWEEN, IN, COALESCE, LEAST ve toplamlarda da düzeltildi.
**Anahtar:** sıfıra bölme, yanlış hata, interval, kesirli gün, kısa devre
