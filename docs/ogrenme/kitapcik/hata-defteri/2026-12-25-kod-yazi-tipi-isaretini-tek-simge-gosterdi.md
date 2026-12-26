<!-- bolum: Arayüz -->
### Kod yazı tipi `>=` işaretini tek simge gösterdi
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi · `site/stil.css` (gizli depo sql-atolyesi ve claude.ai artifact’ı)
**Ne oldu:** Örnek sorgularda `>=` ekranda ⩾ gibi tek simge görünüyordu. SQL öğrenen kişi klavyeden iki karakter yazacağını göremiyordu.
**Kök neden:** JetBrains Mono yan yana gelen işaretleri birleştirir (ligature) ve tarayıcı bunu varsayılan olarak açık tutar. Yerel testlerde Google yazı tipi engellendiği için yedek yazı tipi görünüyor, kusur görünmüyordu.
**Nasıl yakalandı:** Yayından sonra canlı sayfanın ekran görüntüsüne bakıldı.
**Düzeltme:** Kod alanlarında `font-variant-ligatures:none`.
**Kural:** Kod öğreten ya da gösteren ekranda birleşik işaret kapalı olur. Görsel denetim gerçek yazı tipiyle yapılır; yazı tipi engellenmiş görüntü yeterli değildir.
**Koruma:** SQL Atölyesi’nin çevrimdışı testi sorgu kutusunda birleşik işaretin kapalı olduğunu denetler; elle koşulur, çünkü tarayıcı ister ve gizli depoda Actions başlamıyor.
**Türdeş:** Aynı yazı tipi Kesit SQL, Python, Power BI, Excel, İstatistik ve Sırdaş’ta da var. Kesit SQL’de yalnız plan çıktısında kapalı, ötekilerde ayar bulunmadı. Ekranda nasıl göründüğü henüz bakılmadı ve düzeltilmedi: açık.
**Anahtar:** ligature, JetBrains Mono, >=, <>, kod yazı tipi, font-variant-ligatures
