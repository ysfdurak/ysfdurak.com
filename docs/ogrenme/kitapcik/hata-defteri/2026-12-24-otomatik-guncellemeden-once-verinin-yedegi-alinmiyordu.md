<!-- bolum: Sunucu, yük ve yayın -->
### Otomatik güncellemeden önce verinin yedeği alınmıyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sunucu/guncelle/guncelle.py (24 Aralık 2026)
**Ne oldu:** Yeni sürüm veriyi bozarsa geri dönüş yalnız kodu geri alıyordu; en yakın kopya gece 03.30'unkiydi, o günün kayıtları gidebilirdi. Canlıda yaşanmadı.
**Kök neden:** "Şema değişecekse önce yedek al" kuralı belgede, yani hatırlamaya bırakılmıştı.
**Nasıl yakalandı:** Denetimde "bozuk sürüm gelirse veri nereden döner?" sorusu.
**Düzeltme:** Kurulumdan hemen önce o uygulamanın kopyası alınır, alınamazsa kurulmaz, bozulunca haberde dosyanın yeri yazar. Ayrıca yalnız testi yeşil olan commit kurulur.
**Kural:** Geri alma planı kodu ve veriyi birlikte kapsar; elle hatırlanacak adım güvenlik önlemi sayılmaz.
**Koruma:** sunucu/guncelle/test_guncelle.py; sunucu/test/yedek-sqlite.test.sh
**Türdeş:** Cloudflare'daki İvme ve Aday'ın göç öncesi yedeğine bakılmadı.
**Anahtar:** güncelleme, veri kaybı, geri dönüş, göç, yedek
