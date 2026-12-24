<!-- bolum: Ürün ve iş mantığı -->
### Model, paketin gelecek sürümünde kalkacak ayarı kullanıyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `emanet/ogrenme.py` (24 Aralık 2026)
**Ne oldu:** Açılışta scikit-learn uyarısı: "C was deprecated in version 1.10 and will be removed in 1.14".
**Kök neden:** Paket yükseltilirken testler geçti; uyarılar hata sayılmadığı için kimse görmedi.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, sunucu kaydı.
**Düzeltme:** `alpha = 1/C`. Olasılıkların aynı kaldığı ölçüldü (fark 1e-9'dan küçük).
**Kural:** Kaldırılacak ayar uyarısı (FutureWarning) model testinde hata sayılır.
**Koruma:** emanet `tests/test_kalan_24.py`
**Türdeş:** emanet deposunda başka scikit-learn ayarı yok.
**Anahtar:** scikit-learn, FutureWarning, kaldırılan ayar, alpha
