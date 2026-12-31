<!-- bolum: Sunucu, yük ve yayın -->
### Kesit kurum paketleri dört gün geride kaldı, sürüm tetiği hiç çalışmıyordu
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** Kesit SQL, Power BI, Python ve İstatistik: GitHub Release'teki kurum paketi
**Ne oldu:** Canlı site güncelken indirilen kurum paketi 21-22 Aralık'ta kalmıştı; ana dalda 17-21 yeni commit vardı. Kurum, düzeltilmiş hataları eski hâliyle kuruyordu.
**Kök neden:** Paket iş akışı DURUM.md değişince başlıyor. SQL, Power BI ve Python'un yayın dalında DURUM.md yok, İstatistik'inkinde sürüm numarası yok. Tetik bu depolarda hiç çalışamazdı ve çalışmadığını gösteren bir denetim yoktu.
**Nasıl yakalandı:** Kullanıcı "GitHub'da eskiyen yerler var mı" diye sordu; bütün depolarda son etiket ile ana dal karşılaştırıldı.
**Düzeltme:** SQL, Power BI, Python ve İstatistik paketleri iş akışı elle başlatılarak 2026.12.26 olarak yayımlandı.
**Kural:** Yayın tetiği eklenen her depoda tetiğin gerçekten çalıştığı bir kez görülür. Canlının güncel olması paketin güncel olduğunu göstermez.
**Koruma:** `araclar/portfoy/kit_geride.py` haftalık taramada her deponun son yayınını ana dalla karşılaştırır; ürün değişikliği 7 günden uzun pakete girmezse bulgu açar (`araclar/portfoy/test_kit_geride.py` CI'da).
**Türdeş:** Aday Atölyesi, İvme, Pusula ve Termin Olasılığı da son sürümden beri birleşmiş ürün değişikliği taşıyor; sürüm numarası yükseltilerek yayımlanmaları kullanıcıya soruldu.
**Anahtar:** release, kurum paketi, DURUM.md, tetik, Kesit, kit
