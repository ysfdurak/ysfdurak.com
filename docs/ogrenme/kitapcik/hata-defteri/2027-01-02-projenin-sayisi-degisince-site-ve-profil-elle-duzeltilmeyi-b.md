<!-- bolum: Belge ve içerik doğruluğu -->
### Projenin sayısı değişince site ve profil elle düzeltilmeyi bekliyordu
**Etiket:** proje=ysfdurak.com,sorgu-haritasi · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `src/data/projects.ts` (Sorgu Haritası, TR ve EN) ve GitHub profil README'si
**Ne oldu:** Sorgu Haritası'nın kural sayısı 109 olmuşken sitede 95, GitHub profilinde 49 yazıyordu. Aynı sayı 26 Aralık'ta ve 1 Ocak'ta da düzeltilmişti; her yeni sürümde yeniden eskidi.
**Kök neden:** Haftalık denetim farkı buluyor ama sayı elle taşınıyordu. Önceki iki kayıt denetime satır ekledi, elle taşımayı kaldırmadı; iki denetim arasında sayı eski kaldı.
**Nasıl yakalandı:** Kullanıcı "sürüm çıktıkça sayılar sitede ve GitHub'da da nasıl güncellenir" diye sordu; `sayilar.py` o gün çalıştırıldı.
**Düzeltme:** Sayı projede koddan üretilir (`sayilar.json`), site derlenirken oradan okur, profil günlük işle yazar. Site 109, profil 109 oldu.
**Kural:** Her sürümde değişebilen sayı siteye elle yazılmaz; `docs/SAYILAR.md`'deki yoldan gelir. Aynı hata ikinci kez düzeltiliyorsa denetim değil, elle adım kaldırılır.
**Koruma:** `scripts/proje-sayilari.test.mjs` (Site kontrolü, her PR): sitedeki metin sayıyı üretilen dosyadan almıyorsa kırmızı. `site-sayilari.yml` her gün canlı siteyi kaynakla karşılaştırır; düşen ya da %20'den çok artan sayı yayınlanmaz, iş kırmızı olur. Projede `sayilar.json` koddan gerideyse testi durur.
**Türdeş:** Elle taşınan öteki sayılar `araclar/portfoy/sayilar.json`'daki listededir (Kesit uygulamaları, Kıvılcım, Rota notu): `sayilar.py` bütün satırlarda koştu, hepsi bugün doğru. Site ile profil dışında fark çıkmadı.
**Anahtar:** sayı, kural sayısı, sayilar.json, profil, derleme, Sorgu Haritası
