<!-- bolum: Sunucu, yük ve yayın -->
### Özet ve pano dönemin bütün kayıtlarını belleğe aldı, 256 MB'lık kapta sunucu düştü
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** Arıza Defteri: ariza-defteri, server/servis.js (pano, ozet, bulgular), server/toplu.js (gercekUretimTamamla), src/cekirdek/analiz.js Nabız: nabiz, `server/servis.js` (ozet, olgunluk), `server/store.js`
**Ne oldu:** Arıza Defteri: 90 günde 100.000 kayıt varken pano, bulgular ve /v1/uretim "heap out of memory" ile süreci düşürdü (ana dalda da). Nabız: 28 günde 100.000 etiket ve kontrolde kap belleği 320 MB sınırının dibine (310 MB) çıkıyordu.
**Kök neden:** Arıza Defteri: Bütün kayıtlar diziye alınıyor, her bölüm diziyi yeniden kopyalayıp kümeliyordu. Bellek 2 GB varsayılmıştı; kap 256 MB. Nabız: Etiketler veritabanında gruplanmıştı, kontroller hâlâ maddeleriyle satır satır okunuyordu.
**Nasıl yakalandı:** Zor veri turu, ikinci tur: kabın yığın ayarıyla (166 MB) 100.000 kayıt.
**Düzeltme:** ariza-defteri #77: kayıtlar ekipman ve başlangıç sırasıyla tek tek okunur, toplayıcılar yalnız sayaç tutar; pano 134, özet 125, CSV 124 MB. nabiz #103: kontroller ekipman, gün ve vardiyaya göre veritabanında gruplanır; tepe 111 MB.
**Kural:** Bellek ölçümü kabın gerçek sınırıyla yapılır; dönem hesabı satır listesini belleğe almaz. Bir özet SQL'e taşınırken onu besleyen bütün tablolar taşınır.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (npm test): 100.000 kayıt, 64 MB yığınlı ayrı süreçte özet, pano ve üretim · `nabiz/tests/zor-veri-27.test.js` sayıların doğruluğunu sınar (`npm test`); bellek sınırı orada elle ölçüldü. ortak: yok: her projenin hesabı ayrı.
**Türdeş:** CSV dışa aktarmasının sayfa koşulu her parçada dönem başından tarıyordu; düzeltildi. /v1/uretim 26.000 vardiya satırıyla 159 MB. `--max-semi-space-size=8` ayarı geri alındı: iki ölçüm ters sonuç verdi, üretimin Node sürümünde (26.15.1) ölçülemedi. Etiketsiz sorun hesabı son 7 günün kontrollerini hâlâ satır satır okur; bırakıldı.
**Anahtar:** bellek, heap, pano, özet, akış, iterate, mem_limit
