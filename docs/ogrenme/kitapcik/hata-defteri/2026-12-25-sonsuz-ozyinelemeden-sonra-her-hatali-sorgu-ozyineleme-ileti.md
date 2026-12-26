<!-- bolum: Ürün ve iş mantığı -->
### Sonsuz özyinelemeden sonra her hatalı sorgu özyineleme iletisi aldı
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi (claude.ai artifact'ı) · `motor.js` `calistir()`
**Ne oldu:** Durma koşulu olmayan bir CTE çalıştırıldıktan sonra yazılan başka bir hatalı sorgu da (örneğin parantezi eksik) “Özyineleme durmuyor” iletisini gösteriyordu. Doğru bir sorgu çalışana kadar böyle kalıyordu.
**Kök neden:** Özyineleme sayacı ancak sorgu çözümlenip çalıştırılacağı anda sıfırlanıyordu. Çözümlemede düşen sorgu eski sayaçla değerlendiriliyordu.
**Nasıl yakalandı:** Hoyrat test: sonsuz CTE’nin hemen ardından anlamsız metin çalıştırıldı.
**Düzeltme:** Sayaç `calistir()` başında sıfırlanıyor.
**Kural:** Çalıştırmalar arasında kalan sayaç ve bayraklar işlemin ilk satırında sıfırlanır; hata yolu da aynı yerden geçer.
**Koruma:** Gizli sql-atolyesi deposundaki motor testi sonsuz CTE’nin ardından hatalı sorgu çalıştırıp iletiyi denetler; Cloudflare derleme komutunda (npm test) her yayından önce.
**Türdeş:** Aynı motoru kullanan başka proje yok.
**Anahtar:** SQL Atölyesi, özyineleme, CTE, eski durum, sayaç, hoyrat test
