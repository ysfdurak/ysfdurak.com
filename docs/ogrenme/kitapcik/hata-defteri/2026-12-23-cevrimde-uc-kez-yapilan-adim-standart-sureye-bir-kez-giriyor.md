<!-- bolum: Ürün ve iş mantığı -->
### Çevrimde üç kez yapılan adım standart süreye bir kez giriyordu
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=masaustu
**Nerede:** `Web/js/core.js` › `analyzeSteps`, `Core/Study.cs` › `Analysis.Steps`
**Ne oldu:** Kolide 1 "Koli al" ve 3 "Etiketle" 7 saniye sürerken standart 3 saniye çıkıyordu. Aynı ekrandaki çevrim grafiği 7 saniye gösteriyordu.
**Kök neden:** Hesap her adımın çevrimde bir kez yapıldığını varsayıyordu. Varsayım yalnız yardım sayfasında yazılıydı, veride tersi görülünce uyarı yoktu.
**Nasıl yakalandı:** Portföy denetiminde gerçek tıklamalarla üç çevrim ölçüldü, iki toplam karşılaştırıldı.
**Düzeltme:** Katkı, adımın geçtiği çevrimdeki ortalama tekrarla çarpılır ve tabloda (×3) yazar. Tek çevrimlik etütte bir kez sayılır (video-zaman-etudu PR #73).
**Kural:** Hesabın varsayımı veride bozulabiliyorsa veriden okunur ya da ekranda söylenir. Aynı ekrandaki iki toplam birbirini tutmalıdır.
**Koruma:** `Web/tests/v30.test.mjs` ve `Checks/ExtraChecks.cs`, her PR'da.
**Türdeş:** Hesap bu projeye özgü.
**Anahtar:** standart süre, çevrim, tekrar, katkı
