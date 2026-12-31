<!-- bolum: Ürün ve iş mantığı -->
### Yanda açık duran pencerenin üstünden geçen fare, kullanım süresi yazdırıyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** `sunucu/olcum/public/olcum.js` (`etkilesim`); ortak ölçümü kullanan bütün projeler
**Ne oldu:** Kesit Python panelinde bir günde tek kişi, iki derste 2 saat 23 dakika göründü. Kullanıcı kendisinin çalışmadığını, kurulu uygulamaların olduğunu ve sürenin mantıksız geldiğini söyledi. O günkü kaydın nedeni bu hata olabilir; veritabanına bakılmadan kesinleşmez, derse beş kez girilmesini de açıklamaz.
**Kök neden:** Her fare hareketi 60 saniyelik kullanım hakkı veriyordu. Tarayıcı, odakta olmayan ama görünen pencereye de fare hareketi yollar; dakikada bir üstünden geçmek süreyi hiç durdurmuyordu.
**Nasıl yakalandı:** Kullanıcının itirazı üzerine odaksız pencere gerçek tarayıcıda denendi: 200 saniyenin 197'si sayıldı. Daha önceki boşta bekleme denemesi fareyi hiç oynatmadığı için temiz çıkmıştı.
**Düzeltme:** Fare hareketi yalnız pencere odaktayken etkileşim sayılır (olcum.js 15). Tıklama, kaydırma, dokunma ve tuş her zaman sayılır.
**Kural:** Süre ölçümü yalnız "kimse dokunmuyor" ile değil, "kişi başka pencerede çalışıyor" durumuyla da denenir.
**Koruma:** ortak: `sunucu/olcum/test/tarayici_acilis_test.py` odaksız pencere denemeleri (site kontrolü iş akışı, her PR'da); betik bütün projelere tek kaynaktan gider
**Türdeş:** Ortak betiği kullanan bütün projeler aynı düzeltmeyi alır. Kesit Python'un kendi pilot sayacı fare hareketini zaten saymıyor.
**Anahtar:** mousemove, hasFocus, odak, PWA, kurulu uygulama, etkin süre, olcum.js 15
