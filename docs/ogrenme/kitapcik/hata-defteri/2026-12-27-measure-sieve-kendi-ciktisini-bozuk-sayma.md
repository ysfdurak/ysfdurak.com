<!-- bolum: Ürün ve iş mantığı -->
### Araç kendi temiz kopyasını ve sağlam dosyaları "tam okunamadı" saydı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, web/js/core.js
**Ne oldu:** Bütün ilişkileri kaldıran temiz kopyada kalan boş satırlık dosya, son ifadesi "Satış" gibi Türkçe harfle biten dosya ve son satır sonu silinmiş tablo dosyası modelin bütün adaylarını kapatıyordu.
**Kök neden:** Yeni katı kurallar aracın kendi çıktısıyla ve ASCII dışı adlarla sınanmamıştı; JavaScript \w Türkçe harfi kapsamaz.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): denetçinin 65 geçerli yazım biçimi ve kopyanın yeniden yüklenmesi.
**Düzeltme:** measure-sieve #60: boş satırlık ilişki dosyası kabul edilir (0 bayt bildirilir), harf sınıfı Unicode oldu, son satır kuralı tam olduğu kesin iki biçimde uygulanmaz. Bozmada uyarısız yanlış artmadı (14 yerine 12); 540 gerçek dosyada yeni not 0.
**Kural:** Okuyucu katılaştırılınca aracın kendi çıktısı gidiş dönüşle okunur; harf sınıfında \w yerine \p{L}\p{N} kullanılır.
**Koruma:** measure-sieve `tests/tmdl-kalanlar.test.mjs` (CI: `npm test`, mcp klasöründe) · ortak: yok: model okuyucusu bu projeye özgü.
**Türdeş:** 50 gerçek modelde 773 birim silinip kopya yeniden okundu: notlu kopya 0.
**Anahtar:** yanlış alarm, gidiş dönüş, Unicode, Türkçe harf, satır sonu
