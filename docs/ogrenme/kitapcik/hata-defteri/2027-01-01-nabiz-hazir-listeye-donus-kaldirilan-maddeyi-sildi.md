<!-- bolum: Ürün ve iş mantığı -->
### Nabız: "Hazır listeye dön", daha önce kaldırılmış kurum maddesini tamamen siliyordu
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=yuksek · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `server/servis.js` › `kontrolTanimVarsayilan`
**Ne oldu:** Yönetici yeni bir kontrol maddesi ekledi, kaldırdı, sonra "Hazır listeye dön"e bastı. Madde "Kaldırılan maddeler"den de gitti, geri alınamadı. Ekranda "Kaldırılan madde silinmez" yazıyor.
**Kök neden:** Dönüşte kapanacak aktif madde yoksa kurumun bütün tanım satırı siliniyordu. Koşul yalnız aktif maddelere bakıyor, satırda duran kaldırılmış maddeleri saymıyordu. Eski etiket madde metnini o satırdan okuduğu için metin de kayboluyordu.
**Nasıl yakalandı:** Kullanıcının kör testi; istek kaydında sonraki kayıtta maddenin artık hiç gönderilmediği görüldü.
**Düzeltme:** nabiz #118: listede kaldırılmış madde varsa satır silinmez, hazır listeyle birlikte saklanır.
**Kural:** Varsayılana dönen işlem, kullanıcının eklediği ya da kaldırdığı kaydı silmez; "silinmez" diyen ekranın her çıkış yolu testle denenir.
**Koruma:** `nabiz/tests/api.test.js` › "Hazır listeye dönmek, kurumun daha önce kaldırdığı kendi maddesini silmez" (düzeltmeden önce kırmızıydı)
**Türdeş:** `git grep -E "[Vv]arsayilan(a|liste|Liste|Don|_don)|[Hh]azir ?[Ll]iste|[Hh]azır listeye|[Vv]arsayılana dön|sifirla\("`: ysfdurak.com@2ca93b9cee: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@95b5b77901: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 4 dosya eşleşti (hata yok: ayar eşikleri varsayılana döner, eski değerler denetim kaydında kalır; kullanıcı kaydı silinmez) · emanet@e890263feb: 4 dosya eşleşti (hata yok: demonun sıfırlama işi, tanım listesi değil) · ariza-defteri@e4fb5140e0: 3 dosya eşleşti (hata yok: panonun varsayılan dönemi, geri dönüş işlemi yok) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Nabız, Tanımlar, hazır liste, varsayılan, pasif, kaldırılan madde, veri kaybı, madde metni
