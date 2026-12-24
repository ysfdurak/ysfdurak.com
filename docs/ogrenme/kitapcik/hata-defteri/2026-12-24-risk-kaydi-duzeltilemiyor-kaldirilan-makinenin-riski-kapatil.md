<!-- bolum: Ürün ve iş mantığı -->
### Risk kaydı düzeltilemiyor, kaldırılan makinenin riski kapatılamıyordu
**Etiket:** proje=kalkan · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan · `server/servis.js`, risk kartı (24 Aralık 2026)
**Ne oldu:** Yazım hatası kalıcıydı; sökülen makinenin riski listede, panoda ve önerilerde kalıyordu.
**Kök neden:** "Kayıt silinmez" kuralı "kayıt değişmez" diye uygulanmıştı; düzeltme ve geçersiz kılma yolu düşünülmemişti.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: risk uçları sayıldı, düzeltme ucu yoktu.
**Düzeltme:** Gerekçeli düzeltme ve "artık geçerli değil" işareti; eski değer durur, geri alınır, yalnız İSG uzmanı.
**Kural:** Silinmeyen her kayıt türünün düzeltme ve geçersiz kılma yolu olur. Düzeltme, öteki kuralları aşmanın yolu olmamalı: burada bölge değiştirmek puan kilidini kaldırabilirdi, engellendi.
**Koruma:** kalkan `tests/risk-duzeltme.test.js`
**Türdeş:** kalkan bildirim ve kontrol (KAL-05'te çözüldü), DÖF iptali (KAL-03). zimmet periyodik kontrol tarihi hâlâ düzeltilemiyor (kullanıcı kararı bekliyor).
**Anahtar:** düzeltme, geçersiz, silinmez, gerekçe, kural aşma
