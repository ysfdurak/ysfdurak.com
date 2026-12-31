<!-- bolum: Arayüz -->
### Uygulama açılınca ana sayfanın metni ve bağlantıları siliniyordu, Google boş sayfa gördü
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `index.html` `#main`, `app.js` `statikYerlestir()`; Kesit SQL, Power BI ve Python ana sayfaları
**Ne oldu:** Kaynak HTML'de 116 kelime ve altı bağlantı vardı; betik çalışınca 55 kelimelik karşılama kartı kaldı, konu sayfalarına giden bağlantılar silindi. Kesit'in üç uygulamasında ders dizini bağlantısı yalnız `<noscript>` içindeydi.
**Kök neden:** Google sayfayı betik çalıştıktan sonraki hâliyle okur. Tanıtım, uygulamanın yeniden çizdiği kutunun içine konmuştu. Denetimler kaynak HTML'ye bakıyordu; "bağlantı yapısı sağlam" kararı (26 Aralık) da böyle verildi.
**Nasıl yakalandı:** Gösterimi sıfıra inen sitede teknik nedenler elenirken sayfa Chrome'da betikli ve betiksiz açılıp kelime ve bağlantı sayıları karşılaştırıldı.
**Düzeltme:** ingilizce-ogrenme-atolyesi#74 (tanıtım `#main`'in dışında); kesit-sql#109 ve #110, kesit-powerbi#118 ve #119, kesit-python#95 ve #96 (altbilgide ders dizini bağlantısı). İlk denemede SQL'in CSP özeti yenilenmemişti ve uygulama açılmıyordu; yayından önce tarayıcı denemesinde görüldü.
**Kural:** Aramadan ziyaretçi beklenen tek sayfalık uygulamada metin ve iç bağlantılar betik çalıştıktan sonra sayılır. `<noscript>` içindeki bağlantı bağlantı sayılmaz.
**Koruma:** `ingilizce-ogrenme-atolyesi/tests/arama_gorunumu_test.py` (CI; düzeltmeden önce 14/21). Kesit'te otomatik test yok. ortak: yok: her uygulamanın beklenen bağlantısı ayrı, ortak tarama kuralı henüz yazılmadı.
**Türdeş:** 29 Aralık'ta canlıda bakılan: Aday (19 iç bağlantı), Kesit ana sayfa (57), Excel (32), İstatistik (27) sağlam; SQL, Power BI, Python kusurluydu, düzeltildi. Diyalog ve öteki uygulamalara bakılmadı.
**Anahtar:** Googlebot, işlenmiş HTML, noscript, iç bağlantı, dizin, tek sayfalık uygulama
