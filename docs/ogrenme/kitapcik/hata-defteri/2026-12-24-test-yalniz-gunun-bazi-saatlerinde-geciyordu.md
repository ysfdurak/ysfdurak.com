<!-- bolum: Sunucu, yük ve yayın -->
### Test yalnız günün bazı saatlerinde geçiyordu
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `tests/talep-ve-eszamanli.test.mjs` (değişmeyen durum testi)
**Ne oldu:** Öğlen yeşil olan ana dal, kod değişmeden akşamüstü kırmızı oldu; 1.10.0 yayını da bu testte dururdu.
**Kök neden:** Test, desteği bugünün A vardiyasına "planlanan" olarak yazıyordu. Vardiya bitince ürün bunu haklı olarak reddediyor; test yazma isteğinin sonucuna bakmadığı için hata iki adım sonra, başka bir iletiyle görünüyordu.
**Nasıl yakalandı:** Sürüm notu PR'ında testler TR 16.46'da koştu.
**Düzeltme:** Destek yarının tarihine yazılır. Bütün paket saati kaydırılarak günün sekiz ayrı saatinde koşuldu.
**Kural:** Saate bağlı kuralı olan üründe testin tarihi o kuraldan bağımsız seçilir; testler yayından önce günün başka saatlerinde de koşulur. Testin hazırlık adımındaki yazma isteğinin sonucu da denetlenir.
**Koruma:** `tests/talep-ve-eszamanli.test.mjs`: değişmeyen durum yeniden gitmez
**Türdeş:** npm testi olan öteki depolar saat 6 ve 11 saat ileri alınarak koşuldu; yalnız ileri saatte kırılan test çıkmadı. Python testli depolar bu yolla denenmedi.
**Anahtar:** saate bağlı test, vardiya bitişi, bitişi geçmiş destek, kırılgan test, tarih kaydırma
