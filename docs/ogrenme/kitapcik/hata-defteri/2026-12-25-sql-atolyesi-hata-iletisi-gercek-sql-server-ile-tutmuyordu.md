<!-- bolum: Ürün ve iş mantığı -->
### SQL Atölyesi hata iletisi gerçek SQL Server ile tutmuyordu
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi (claude.ai artifact'ı) · `motor.js` ve “SSMS’te göreceğin ileti” satırı
**Ne oldu:** Uygulama “SSMS’te göreceğin ileti” diye gösterdiği metinlerin bir kısmını tahminle yazıyordu: tek tabloda sütunun önüne tablo adı konmuyordu, toplama varken ORDER BY’daki tek sütun hata vermiyordu (sunucuda 8127), DISTINCT ile listede olmayan sütuna göre sıralama geçiyordu (145), adsız CTE sütunu geçiyordu.
**Kök neden:** İletiler belgeden ve bellekten yazılmış, gerçek sunucuda hiç koşulmamıştı.
**Nasıl yakalandı:** Uygulamadaki bütün sorgular kullanıcının bilgisayarındaki SQL Server 2019’da çalıştırılıp motorun sonucu ve iletisiyle karşılaştırıldı (önce 425, sonra 1.278 sorgu).
**Düzeltme:** Kurallar motora eklendi, iletiler sunucudakiyle eşitlendi. Kalan farklar: birden çok ileti dönen durumda yalnız biri gösteriliyor.
**Kural:** “Gerçek üründe şunu göreceksin” diyen her metin gerçek üründe bir kez çalıştırılarak yazılır.
**Koruma:** Gizli sql-atolyesi deposunda kayıtlı 1.290 sorgu sonucu, Cloudflare derleme komutunda (npm test) her yayından önce karşılaştırılır; fark varsa yayın olmaz. Beklenen iletiler de bu kayıtta.
**Türdeş:** Kesit SQL’deki hata iletileri aynı soruyla taranmadı; ayrı iş olarak açık.
**Anahtar:** SQL Atölyesi, SQL Server, hata iletisi, SSMS, 8127, 145, 8120, sağlama
