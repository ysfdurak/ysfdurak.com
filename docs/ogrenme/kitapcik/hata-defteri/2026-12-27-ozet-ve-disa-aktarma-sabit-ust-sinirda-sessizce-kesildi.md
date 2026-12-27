<!-- bolum: Ürün ve iş mantığı -->
### Özet ve dışa aktarma sabit üst sınırda sessizce kesildi
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=ajan · uygulanir=hepsi
**Nerede:** Arıza Defteri (özet, Pareto, arizalar.csv), Nabız (yönetici özeti, etiketler.csv), Kıvılcım (seri), Teşvik Laboratuvarı (kademeli kural)
**Ne oldu:** Dört projede altı bulgu. Arıza Defteri'nde dönemde 100.000'den çok kayıt olunca özet, Pareto ve kayıp dağılımı yalnız en yeni 100.000 kaydı saydı; dışa aktarma aynı sınırda kesildi. Nabız'da yönetici özeti ve Excel çıktısı 20.000 etikette kesildi, belge "bütün satırlar" diyordu. Kıvılcım'da seri 500 kayıtlık geçmiş sınırıyla kesildi. Teşvik Laboratuvarı'nda 8'den çok kademeli kural sıralamadan önce kırpıldı. Hiçbirinde uyarı yoktu. Denetçi kod okumasıyla Zimmet ve Destek Merkezi'nde de aynı türden sınırlar gördü (çalıştırılmadı).
**Kök neden:** Yükü sınırlamak için konan liste sınırı, o listeden hesaplanan özete de uygulandı. Sınıra takılındığı hiçbir yerde söylenmedi ve belgede yazmadı.
**Nasıl yakalandı:** 27 Aralık 2026 zor veri turu: her bulguyu bir test ajanı buldu, ayrı bir denetim ajanı taze klonda yeniden üretti (74 doğrulanmış bulgu). Girdi: sınırın bir fazlası kadar kayıt.
**Düzeltme:** proje düzeltmeleri ayrı PR'larda, 27 Aralık 2026 zor veri turu.
**Kural:** Özet kesilmiş listeden hesaplanmaz. Liste ve dışa aktarma sınırlanabilir ama sınıra takılınca ekranda ve dosyada "ilk N kayıt gösteriliyor, toplam M" yazar; sınır DURUM.md'de durur. Tam metin: `docs/KONTROL_LISTESI.md` → "Kural: zor veri" K2.
**Koruma:** `araclar/guvenlik/tara.py` → `sessiz-ust-sinir` (her projenin PR'ında; `araclar/guvenlik/test_tara.py` → `ZorVeri`). Projede davranış testi: sınır + 1 kayıtla özet gerçek sayıyı verir.
**Türdeş:** Kural bütün portföyde koşuldu: 17 depoda 40 eski bulgu (sirdas 9, nabiz 6, kesit-sql 3, otopano 3, termin-olasiligi 3); düzeltilmedi. Kuralın göremediği: sınırı başka dosyadaki sabitten ya da değişkenden alan sorgu.
**Anahtar:** LIMIT, üst sınır, slice, take, kesildi, Pareto, özet, dışa aktarma, 100.000, 20.000, sessiz
