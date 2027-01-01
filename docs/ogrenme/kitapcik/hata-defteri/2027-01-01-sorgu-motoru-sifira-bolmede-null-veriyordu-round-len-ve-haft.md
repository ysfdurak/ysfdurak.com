<!-- bolum: Ürün ve iş mantığı -->
### Sorgu motoru sıfıra bölmede NULL veriyordu; ROUND, LEN ve hafta da farklıydı
**Etiket:** proje=ortak · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik
**Nerede:** gizli sql-atolyesi deposunun sorgu motoru
**Ne oldu:** Öğrenci 10/0 için NULL, ROUND(x,-2) için yuvarlanmamış sayı, LEN için fazla boşluk, hafta için ISO haftası gördü; ileti çıkmadı.
**Kök neden:** SQLite davranışı T-SQL sanılmıştı; doğrulanmış 1.807 sorguda bu dört durum yoktu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sql-atolyesi#6: sıfıra bölmede SQL Server'ın 8134 iletisi; ROUND, LEN ve hafta kuralları eklendi, yuvarlama tam sayıyla yapılır.
**Kural:** Lehçe çeviren motorda her işlev sınır değerle (0, eksi, sondaki boşluk, yıl sonu) hedef sunucunun belgesine göre denenir. Ondalık yuvarlama kesin aritmetikle yapılır ve rastgele değerlerde ayrı bir hesapla karşılaştırılır.
**Koruma:** gizli sql-atolyesi deposunda motor testi ve yuvarlama örnekleri (npm test, derleme kapısı)
**Türdeş:** yok: T-SQL'i SQLite üstünde çalıştıran iki motor var; Kesit SQL'in motoru ayrı koddur ve aynı turda kendi bulgularıyla denendi
**Anahtar:** sıfıra bölme, 8134, ROUND, LEN, WEEK, T-SQL, SQLite, lehçe
