<!-- bolum: Ürün ve iş mantığı -->
### İkinci istemci onay uyarılarını göstermiyordu
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Destek Merkezi Access istemcisi (24 Aralık 2026)
**Ne oldu:** Web'de "puantajda işe gelmemiş" uyarısı sorulurken Access'ten onaylayan aynı kaydı tek tıkla geçiriyordu.
**Kök neden:** Dondurulan istemci, sunucuya sonradan eklenen uyarılardan habersiz kaldı.
**Nasıl yakalandı:** Aynı kayda iki istemciden bakılınca.
**Düzeltme:** Access istemcisi kaldırıldı (kullanıcı kararı). Eski form 410 ve "tarayıcıdan gir" iletisi alır.
**Kural:** Dondurulan istemci karar verdiremez: yeni uyarı ona ulaşmıyorsa ya güncellenir ya kaldırılır.
**Koruma:** `destek-merkezi` tests/local.test.mjs (eski başlık 410 alır).
**Türdeş:** Masaüstü sürümü olan projelerde çekirdek ortak.
**Anahtar:** Access, ikinci istemci, onay uyarısı
