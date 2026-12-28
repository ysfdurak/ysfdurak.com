<!-- bolum: Belge ve içerik doğruluğu -->
### Sorgu Haritası'nın kural sayısı üç yerde üç farklıydı
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** Sorgu Haritası README, site proje sayfası, GitHub profil sayfası; ayrıca Kesit İstatistik'in site metni
**Ne oldu:** Kural sayısı README'de 41, sitede 40, GitHub profilinde 38 yazıyordu. Kesit İstatistik'in görev sayısı içerikte 363, sitede 360'tı.
**Kök neden:** `sayilar.py` yalnız `sayilar.json`'a yazılmış sayılara bakıyor. Bu sayılar listeye hiç eklenmemişti, profil sayfası da denetlenen depolar arasında değildi.
**Nasıl yakalandı:** Kullanıcı GitHub'daki içeriğin de kontrol edilmesini istedi; README, site ve profildeki sayılar yan yana konuldu.
**Düzeltme:** Site 41 ve 363, profil 41 oldu.
**Kural:** Bir sayı ikinci bir yere yazılırken aynı değişiklikte `sayilar.json`'a satırı eklenir. "Tutarlı" çıktısı yalnız listedeki sayılar için geçerlidir.
**Koruma:** `araclar/portfoy/sayilar.py` haftalık taramada bu üç sayıyı ve GitHub profilini de karşılaştırır (`araclar/portfoy/sayilar.json`).
**Türdeş:** Kesit uygulamaları ve Diyalog Atölyesi içerikten sayıldı; Pusula, Emanet ve Kıvılcım'da README ile site yazısı karşılaştırıldı. Başka fark çıkmadı.
**Anahtar:** sayı, kural sayısı, README, profil, sayilar.json
