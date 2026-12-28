<!-- bolum: Ürün ve iş mantığı -->
### SQLite'ta tamsayı ortalaması için "kesir atılır" uyarısı yanlıştı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/rules.js` (avgInt), `web/js/i18n.js`
**Ne oldu:** Şema verilince SQLite'ta `AVG(tamsayı)` orta uyarı alıyor, "2, 3, 3 → 2" deniyordu; temiz sorgu 100 yerine 93 puan alıyordu. SQLite gerçekte 2,667 verir.
**Kök neden:** Tamsayı bölmede kesri atan lehçelerin (SQL Server, SQLite) ortalamada da atacağı varsayıldı. İki davranış ayrıdır: SQLite'ta 5/2 = 2, ama AVG kesirlidir. Testler kuralı yalnız SQL Server'da deniyordu.
**Nasıl yakalandı:** Kural listesi araştırmasında programın iddiası gerçek SQLite'ta çalıştırılarak.
**Düzeltme:** Uyarı yalnız SQL Server'da; metinden SQLite çıkarıldı. Bölme uyarısı değişmedi.
**Kural:** Lehçeye bağlı kural, benzer bir kuraldan lehçe listesi almaz; her lehçe belgeden ya da çalıştırılarak doğrulanır, doğrulanamayan "doğrulanmadı" diye yazılır.
**Koruma:** sorgu-haritasi `tests/turler.test.mjs` "AVG(tamsayı) uyarısı SQL Server'da çıkar": iki kural sekiz lehçenin hepsinde denenir. ortak: yok: kural bu projeye özgü.
**Türdeş:** Tamsayı bölme listesi (SQL Server, PostgreSQL, SQLite) denetlendi; SQLite ve PostgreSQL çalıştırılarak doğru bulundu. BigQuery ortalaması doğrulanmadı. Redshift ayrı lehçe değil, PostgreSQL seçilirse uyarı çıkmaz.
**Anahtar:** AVG, tamsayı ortalaması, SQLite, lehçe, yanlış uyarı, avgInt
