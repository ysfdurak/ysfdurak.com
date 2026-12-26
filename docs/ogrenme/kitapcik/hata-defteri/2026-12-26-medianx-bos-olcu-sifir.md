<!-- bolum: Belge ve içerik doğruluğu -->
### Kitapçık “MEDIANX boş değeri atlar” diyordu, Power BI 0 sayıyor
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** SQL + Power BI Kitapçığı ve SQL Atölyesi, Bölüm 32 (üye başına harcamanın medyanı)
**Ne oldu:** `MEDIANX ( VALUES ( SporUye[UyeID] ), [Toplam Ücret] )` için 380 yazılmıştı; Power BI Desktop 365 verdi. Hiç kaydı olmayan üyenin boş toplamı listeye 0 olarak girdi.
**Kök neden:** AVERAGEX'in boşu atlaması MEDIANX için de geçerli sanıldı ve beklenen değer SQL karşılığından yazıldı. SQL'de kaydı olmayan üye gruplamada hiç oluşmaz.
**Nasıl yakalandı:** Power BI bölümlerindeki ölçüler Power BI Desktop'ta 361 denemeyle beklenen değerle karşılaştırıldı; tutmayan tek ölçü buydu.
**Düzeltme:** Liste olgu tablosundan alınıyor (`VALUES ( SporKatilim[UyeID] )`), sonuç 380. Konu anlatımına fark yazıldı. Küçük modelde ayrıca denendi: MEDIANX ve PERCENTILEX.INC boş ölçüyü 0 sayıyor; AVERAGEX, MINX, STDEVX.S ve COUNTX atlıyor.
**Kural:** DAX örneğinin beklenen değeri SQL karşılığından değil Power BI'dan alınır; boş değer içeren örnek ayrıca denenir.
**Koruma:** Otomatik değil: Power BI Desktop gerekiyor ve yalnız kullanıcının bilgisayarında var. ortak: yok: DAX motoru CI'da çalışmıyor.
**Türdeş:** Kitapçıkta MEDIANX yalnız bu bölümde geçiyor. Kesit Power BI'da motor doğru hesaplıyordu ama iki açıklama “boş döner ve hesaba katılmaz” diyordu; kesit-powerbi `claude/medianx-bos` (yayın ve kaynak) dallarında düzeltildi.
**Anahtar:** DAX, MEDIANX, PERCENTILEX.INC, AVERAGEX, BLANK, boş değer
