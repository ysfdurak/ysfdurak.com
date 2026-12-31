<!-- bolum: Ürün ve iş mantığı -->
### Uzun yanıtı geri açmak sekmeyi 189 saniye dondurdu
**Etiket:** proje=sirdas · tarih=2026-12-30 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=hepsi
**Nerede:** sirdas · `src/app.js` `renderRestore`, `restoreFile`
**Ne oldu:** 200.000 satırlık CSV "Yanıt dosyasını aç" ile verilince sayfa GitHub makinesinde 189 saniye, yerelde 15 saniye yanıt vermedi.
**Kök neden:** Maskeleme arka plan hesaplayıcısındaydı, geri açma ise sayfanın kendisinde çalışıyordu. Ayrıca 10 MB'lık metin bir yazı kutusuna konuyordu; kutunun yerleşimi tek başına yerelde 4 saniye sürüyordu.
**Nasıl yakalandı:** Haftalık hoyrat testi üç hafta üst üste kırmızıydı; açık issue okununca aynı dosya yerelde profille ölçüldü.
**Düzeltme:** Uzun yanıt arka planda açılır, sayfaya yalnız ekranda görünecek parça ve metnin tamamı döner. 200.000 karakterden uzun metin dosyası kutuya yazılmaz, açılmış hâliyle iner. Sürüm 1.4.1.
**Kural:** Bir hesap arka plana taşınırken tersi (geri alma, geri açma) de taşınır. Büyük metin yazı kutusuna konmaz.
**Koruma:** ortak: `sablonlar/ekran-testleri/hoyrat.py` "donma". Projede: sirdas `test/tarayici/duman_test.py` (60.000 satır, sayfa en çok 3 sn bekler) ve `test/uzun-yanit.test.js`.
**Türdeş:** Hoyrat testinin dosya bölümü bütün projelerde aynı 200.000 satırla koşar; başka projede donma yok.
**Anahtar:** worker, donma, textarea, büyük dosya, geri açma
