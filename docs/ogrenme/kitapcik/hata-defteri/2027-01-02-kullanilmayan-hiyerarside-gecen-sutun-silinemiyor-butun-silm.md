<!-- bolum: Ürün ve iş mantığı -->
### Kullanılmayan hiyerarşide geçen sütun silinemiyor, bütün silme düşüyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `desktop-dugmesi/measure-sieve.ps1` (`Remove-Tried`)
**Ne oldu:** Yayından önce yakalandı (1.13.0). Açık modelden 75 öğe silinirken bir sütun kullanılmayan bir hiyerarşinin düzeyiydi; motor değişikliği reddetti, hiçbir öğe silinmedi. Model zarar görmedi.
**Kök neden:** Dosyadan kopya üreten yol hiyerarşi düzeyini de çıkarıyordu (`clean.js`), açık modele yazan yeni yol aynı bağı bilmiyordu. Aynı iş iki yerde ayrı yazıldı.
**Nasıl yakalandı:** Sekiz ağır gerçek raporda bütün adayları silen CI sınamasında. Küçük örnek raporda böyle bir hiyerarşi yoktu.
**Düzeltme:** Sütunla birlikte ona bağlı düzey, düzeyi kalmayan hiyerarşi de silinir; kalan düzeylerin sırası yeniden verilir.
**Kural:** Var olan bir işin ikinci yolu yazılırken birincinin temizlediği bağlar listelenir ve ikincisinde tek tek aranır.
**Koruma:** measure-sieve deposunun "Power BI Desktop düğmesi" iş akışı: `desktop-dugmesi/test/zor-raporlar.ps1` sekiz raporda `agir-sil.ps1` ile bütün adayları siler ("Artificial Intelligence Sample" bu durumu taşır).
**Türdeş:** Silmede çıkan öteki bağlar bakıldı: ilişki, sıralama, rol ve takvimde geçen sütun aday olmuyor; perspektif ve çeviri kaydını motor kendisi siliyor.
**Anahtar:** hiyerarşi, sütun silme, TOM, Measure Sieve, gerçek rapor
