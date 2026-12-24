<!-- bolum: Ürün ve iş mantığı -->
### Sığmayan sipariş dosyasından sonra yenileyince eski dosya sessizce açılıyordu
**Etiket:** proje=sorter-studio · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorter-studio · `src/arayuz.js` `kaydet()` (24 Aralık 2026)
**Ne oldu:** 120.000 satırda depo doldu; sayfa yenilenince önceki 20.000 satırlık dosya uyarısız geldi, karar eski veriyle çıkabilirdi.
**Kök neden:** Yazma başarısız olunca eski kayıt yerinde duruyordu. Satırlar ham nesne olarak saklandığı için sınır da erken doluyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: 120.000 satır yüklenip sayfa yenilenerek.
**Düzeltme:** Satırlar sıkı yazılıyor (120.000 satır ~2 milyon harf). Yine de sığmazsa satırlar bırakılıp ayarlar saklanıyor, açılışta hangi dosyanın saklanamadığı yazıyor.
**Kural:** Yazma başarısızsa depodaki eski kayıt da geçersizdir: ya silinir ya açılışta söylenir. Kayıt biçimi en büyük gerçek dosyayla ölçülür.
**Koruma:** sorter-studio `test/ekran.py` (120.000 satır, sığmayan 260.000 satır, yenileme)
**Türdeş:** sorter-studio'da localStorage'a yazan tek yer `kaydet()`. unite-atolyesi yeni yedek yüklemesi yazma sonucunu okuyor.
**Anahtar:** QuotaExceededError, depo dolu, eski veri geri geldi, yenileyince
