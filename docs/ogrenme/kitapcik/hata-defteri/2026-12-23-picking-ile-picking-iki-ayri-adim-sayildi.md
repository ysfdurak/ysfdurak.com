<!-- bolum: Ürün ve iş mantığı -->
### "PICKING" ile "Picking" iki ayrı adım sayıldı
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-22 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Video Zaman Etüdü, önce/sonra ve gözlemci karşılaştırması (22 Aralık 2026)
**Ne oldu:** Türkçe küçük harf kuralı "PICKING"i "pıckıng" yapıyor; "picking" ile eşleşmiyordu. İngilizce etütte aynı adım iki satıra bölünüyordu.
**Kök neden:** Ad eşleştirme anahtarı yalnız Türkçe adlarla sınanmıştı.
**Nasıl yakalandı:** İngilizce kullanım için ad eşleştiren yerler okununca.
**Düzeltme:** Anahtar ı ve i'yi aynı sayar; tarayıcı ve Windows aynı kuralı kullanır (video-zaman-etudu #66).
**Kural:** Ad eşleştiren anahtar iki dilde de dener: büyük harfli İngilizce ve büyük harfli Türkçe.
**Koruma:** `video-zaman-etudu/Web/tests/v29.test.mjs` ve `video-zaman-etudu/Checks/V2Checks.cs`, her PR'da.
**Türdeş:** Destek Merkezi ve ortak içe aktarma paketi ı/i'yi zaten birleştiriyor; öbür projeler bu işte tek tek okunmadı.
**Anahtar:** büyük küçük harf, ı i, toLocaleLowerCase, eşleştirme
