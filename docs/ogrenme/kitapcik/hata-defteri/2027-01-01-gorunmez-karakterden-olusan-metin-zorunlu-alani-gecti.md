<!-- bolum: Ürün ve iş mantığı -->
### Görünmez karakterden oluşan metin zorunlu alanı geçti
**Etiket:** proje=nabiz,ariza-defteri,kalkan,diyalog-atolyesi · tarih=2027-01-01 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** nabiz, ariza-defteri, kalkan `server/servis.js` › metin; diyalog-atolyesi `src/cekirdek/oturum.js` › temizle
**Ne oldu:** Listede açıklaması boş görünen etiket oluştu; Diyalog'da boş görünen soru bir hak harcadı.
**Kök neden:** `trim()` sıfır genişlikli boşluğu (U+200B) atmaz; metin dolu sayıldı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** nabiz#117, ariza-defteri#89, kalkan#94, diyalog-atolyesi#98: zorunlu metin denetiminde görünmez karakterler (`\p{DI}`) atılıp boşluğa bakılır, yazılan metin değişmez.
**Kural:** Zorunlu metin denetimi görünür karakter arar; testte U+200B ile dolu metin de bulunur.
**Koruma:** `nabiz/tests/sayilar-ocak-2027.test.js`; `ariza-defteri/tests/sayilar-ocak-2027.test.js`; `kalkan/tests/kayit-guvencesi.test.js`; `diyalog-atolyesi/tests/cekirdek.test.js`
**Türdeş:** Zorunlu metni sınayan kod arandı. `git grep -E "\\p\{(DI|Cf)\}|const metin = \(v|(gerekce|reason|not|aciklama)\)?\??\.trim\(\)"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 1 dosya eşleşti (aynı hata var: gerekçe `trim()` uzunluğuyla sınanır (kod okundu). Küçük bulgu olarak yazıldı) · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (aynı hata var: gerekçe `trim()` ile sınanır (kod okundu). Küçük bulgu olarak yazıldı) · destek-merkezi@335e708afc: 1 dosya eşleşti (aynı hata var: ret gerekçesi `trim()` uzunluğuyla sınanır (kod okundu). Küçük bulgu olarak yazıldı) · termin-olasiligi@ed9e8c8cc9: 1 dosya eşleşti (yalnız denetim karakterini temizler; boş görünen ad yalnız kullanıcının kendi tarayıcısında) · zimmet@6404e5b0d4: 1 dosya eşleşti (aynı hata var: projenin `metin` işlevi denendi, tek U+200B bir harf sayıldı; beş tanesi iptal gerekçesi olur. Küçük bulgu olarak yazıldı) · emanet@e890263feb: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** U+200B, sıfır genişlikli boşluk, görünmez karakter, zorunlu alan, trim
