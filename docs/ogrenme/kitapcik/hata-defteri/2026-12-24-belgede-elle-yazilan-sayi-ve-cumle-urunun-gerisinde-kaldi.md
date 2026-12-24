<!-- bolum: Belge ve içerik doğruluğu -->
### Belgede elle yazılan sayı ve cümle ürünün gerisinde kaldı
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `README.md`, `docs/PROJE.md` (24 Aralık 2026)
**Ne oldu:** README "71 test" ve "Arayüz Türkçedir" diyordu; testler 77'ydi ve İngilizce sürüm vardı. Rehber de 166 yerine 122 senaryo yazıyordu.
**Kök neden:** Değişen sayı birden çok belgeye elle yazılmıştı. Aynı sayı 18 Aralık'ta da bir kez düzeltilmişti.
**Nasıl yakalandı:** Belge ile `npm test` çıktısının karşılaştırılması.
**Düzeltme:** README'den test sayısı kalktı, dil cümlesi düzeldi; rehberdeki sayılar dosyalardan yeniden sayıldı ve tarihli yazıldı.
**Kural:** Her değişiklikte artan sayı README'ye yazılmaz; rehberde yazılacaksa ölçüm tarihiyle yazılır.
**Koruma:** Otomatik koruma yok; sayı kaldırıldığı için README tarafında yeniden eskiyecek bir şey kalmadı.
**Türdeş:** Depodaki bütün belgelerde 71, 122 ve 366 arandı; kalanlar değişiklik günlüğündeki tarihli eski kayıtlar.
**Anahtar:** README, test sayısı, eskiyen belge, çift bilgi
