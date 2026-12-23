<!-- bolum: Claude'un çalışma ortamı -->
### Birleştirme komutu yanlış depoda çalıştı, birleşti sanıldı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=dusuk · bulan=claude · uygulanir=claude-ortami
**Nerede:** `araclar/claude/pr.sh birlestir` (23 Aralık 2026)
**Ne oldu:** Otopano'nun 17 numaralı PR'ı için verilen birleştirme komutu Bütçe Sapma klasöründe çalıştı. O deponun 17'si Kasım'da birleşmişti; betik hata vermediği için iş bitti sanıldı.
**Kök neden:** Betik depoyu bulunduğu klasörden alıyor ve PR'ın açık olup olmadığına bakmıyordu.
**Nasıl yakalandı:** Otopano'da PR'ın hâlâ açık olduğu görülünce. Zarar olmadı.
**Düzeltme:** `birlestir` PR kapalı ya da zaten birleşmişse depo adını ve başlığı yazıp hata koduyla duruyor.
**Kural:** Numarayla iş yapan komut, neyin üstünde çalıştığını yazar ve yapılacak iş kalmamışsa başarı dönmez.
**Koruma:** `araclar/claude/test_pr.sh`: zaten birleşmiş PR'da hata kodu bekleyen durum.
**Türdeş:** `pr.sh ac` ve `guncelle` dalın kendisiyle çalışıyor, numara almıyor.
**Anahtar:** pr.sh, birlestir, yanlış depo, worktree, zaten birleşmiş
