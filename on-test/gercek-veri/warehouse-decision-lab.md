# Warehouse Decision Lab: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** warehouse-decision-lab #33 · **Ayrıntı:** o depoda `docs/17-gercek-veri.md`

Dış dosya indirilmedi; yayımlanmış iki ölçü kullanıldı (Politecnico di Milano market deposu, 2,35 milyon toplama; Pallite toplama hızı aralıkları).
**Bulunan:** Örnek toplama hızı yayımlanan aralıkta. Satırda çok adet olan işte varsayılan süreler 2,2 kat yavaş; girilecek değerler belgeye yazıldı, varsayılan değişmedi.
**Açık kalan:** Tek bir deponun sipariş ve süre kaydı uçtan uca çalıştırılmadı. Aday: Kanada ayakkabı deposu açık veri kümesi; bu ortamdan indirilemedi.
**Büyük veri (23 Aralık 2026):** 140.000 siparişlik set 0,3 saniye. Benzetim bilinçli olarak ilk 5.000 siparişle sınırlı ve ekranda yazıyor.
**Rota (29 Aralık 2026):** Bartholdi ve Hackman örneğinde 60 birim, kitapla aynı. Kesin çözüme (Ratliff ve Rosenthal) göre varsayılan yöntem %7–11, "en iyisini seç" %1–2 uzun; kalıcı test, o depoda docs/17.
**Esnek S (29 Aralık 2026):** sahadaki toplayıcının S yürüyüşü eklendi (R7.32). 10 koridor, 10 durakta katı S 336 m, esnek S 282 m, en kısa 249 m.
