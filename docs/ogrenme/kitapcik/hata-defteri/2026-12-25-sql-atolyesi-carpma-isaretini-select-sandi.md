<!-- bolum: Ürün ve iş mantığı -->
### SQL Atölyesi çarpma işaretini SELECT * sandı
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi (o gün yalnız claude.ai artifact'ı; deposu aynı gün açıldı) · `motor.js` GROUP BY denetimi
**Ne oldu:** `SELECT SUM(Adet) * SUM(Fiyat)` ve `SUM(x) * COUNT(*)` sorguları, geçerli oldukları hâlde “GROUP BY olan sorguda SELECT * yazılamaz” hatası veriyordu. Yalnız deneme sırasında görüldü, yayına çıkmadan düzeldi; ama denetim eski sürümde de vardı.
**Kök neden:** Toplamalar ifadeden çıkarılınca geriye tek başına `*` kalıyordu. Denetim özgün ifadeye değil kalana bakıyordu.
**Nasıl yakalandı:** Yeni soruların 1.278 sorgusu uygulamanın motorunda çalıştırılıp hata verenler tek tek okundu.
**Düzeltme:** Yıldız denetimi artık özgün ifadenin son parçasına bakıyor.
**Kural:** Sadeleştirilmiş ifade üzerinde karar veren denetim, kullanıcıya hata göstermeden önce özgün ifadeyle doğrulanır.
**Koruma:** Gizli sql-atolyesi deposunda kayıtlı 1.290 sorgu sonucu, Cloudflare derleme komutunda (npm test) her yayından önce karşılaştırılır; fark varsa yayın olmaz.
**Türdeş:** Öteki SQL öğrenme motorları (Kesit SQL) bu motoru kullanmıyor; türdeş taraması bu oturumda yapılmadı.
**Anahtar:** SQL Atölyesi, motor, GROUP BY, SELECT *, çarpma, yanlış hata
