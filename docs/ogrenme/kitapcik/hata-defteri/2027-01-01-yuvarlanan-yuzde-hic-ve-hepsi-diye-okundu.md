<!-- bolum: Ürün ve iş mantığı -->
### Yuvarlanan yüzde "hiç" ve "hepsi" diye okundu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/model.ts` (yuzde), `lib/dashboard.ts`, `lib/recognition.ts`
**Ne oldu:** 300 kişide 1 kişi öneri verince "%0", 299 kişide "%100" yazdı.
**Kök neden:** Yüzde tam sayıya yuvarlanıyor, uçlar ayrı ele alınmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: 0 ve 100 yalnız gerçekten hiç ya da hepsi olunca yazılır; uçlarda bir ondalık.
**Kural:** Oran gösteren işlev 1/N ve (N-1)/N ile büyük N'de denenir.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** Payı yüzdeye yuvarlayan kod arandı, 299/300 gibi uçların ne yazdığına bakıldı. `git grep -E "Math\.round\([^;]{0,60}(\* ?100|100 ?\*)|round\([^;]{0,60}100 ?\*|round\([^;]{0,60}\* ?100"`: ysfdurak.com@49b5b15511: 6 dosya eşleşti (yalnız yöneticinin gördüğü ölçüm sayfası ve örnek veri) · aday_atolyesi@46b9f9460d: 4 dosya eşleşti (102 soruluk testte ilerleme çubuğu ve doğru oranı; yanında sayı yazar) · pusula-is-takip@31cee8fae0: 2 dosya eşleşti (aynı hata var: proje ilerlemesi 300 işin 299'u bitince 100 olur (kod okundu). Küçük bulgu olarak yazıldı) · destek-merkezi@335e708afc: 6 dosya eşleşti (saatin iki ondalığa yuvarlanması, yüzde değil) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 8 dosya eşleşti (olasılık ekranda "<1" ve ">99" diye yazılır, doğru; kalanı dışa aktarma ve uyarı metni) · nabiz@f7d902c549: 5 dosya eşleşti (OEE bir ondalıkla; tam sayıya yuvarlanan kalan oranlar payda ile birlikte yazılır) · zimmet@6404e5b0d4: 1 dosya eşleşti (hasar oranı bir ondalıkla) · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 6 dosya eşleşti (aynı gösterim var: model olasılığı tam yüzdeye yuvarlanır (kod okundu). Küçük bulgu olarak yazıldı) · ariza-defteri@a643a6732e: 2 dosya eşleşti (oranlar bir ondalıkla) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** yuvarlama, yüzde, %0, %100, katılım
