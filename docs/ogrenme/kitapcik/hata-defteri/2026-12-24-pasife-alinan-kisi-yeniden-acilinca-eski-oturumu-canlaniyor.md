<!-- bolum: Güvenlik ve gizlilik -->
### Pasife alınan kişi yeniden açılınca eski oturumu canlanıyor
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip `server/app.js` (/api/workspace, action member), `server/oauth.js` (24 Aralık 2026)
**Ne oldu:** Kişi pasife alınıp hemen etkinleştirilince eski çerezi 200 dönüyor, Claude erişim ve yenileme anahtarı çalışmaya devam ediyordu.
**Kök neden:** İptal tembeldi: oturum yalnız kişi pasifken istek yaparsa siliniyordu. Etkinleştirme hesap bağını sıfırlıyor ama oturuma dokunmuyordu.
**Nasıl yakalandı:** Denetimde iki adım arasında hiç istek yapmadan eski çerez denendi.
**Düzeltme:** Üye kaydından önce ve sonra erişim karşılaştırılıyor; değiştiyse oturumlar, bekleyen izin/kod, erişim ve yenileme anahtarları ve izin kaydı siliniyor. Başka alanda üyeliği sürenin oturumu kapanmaz.
**Kural:** Erişimi kapatan işlem oturumu ve bütün uzun ömürlü anahtarları aynı anda iptal eder; "sonraki istekte bakarız" iptal değildir. Test, arada istek yapmadan kapat-aç dener.
**Koruma:** tests/server/server.test.js (PUS-03, iki test), tests/server/oauth.test.js (PUS-03)
**Türdeş:** destek-merkezi (tests/tur2-19-aralik.test.mjs) ve ivme-oneri-kaizen (tests/pasif-oturum.integration.cjs): 19 Aralık 2026'da düzeltilmiş, testi var. termin-olasiligi: oturum yok. Zimmet, Kalkan ve Nabız'da yalnız anahtar sözcük arandı, davranış denenmedi. 1 Ocak 2027: Nabız'da aynı hata çıktı, nabiz#119 ile düzeltildi; Zimmet ve Kalkan'da oturum kapatmayla birlikte silinir (kod okundu).
**Anahtar:** oturum, pasif, yeniden etkinleştirme, çerez, OAuth, iptal
