<!-- bolum: Ürün ve iş mantığı -->
### Üst düzey yalnız süreyi kısaltıyordu, sözcük havuzu dört oturumda bitiyordu
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kivilcim-zihin-oyunlari · `sozcukler.js` (Kelime Avı, Anlam Eşi, Hangisi Farklı?) (24 Aralık 2026)
**Ne oldu:** Kelime Avı 9-10. düzeyde 20 sözcük vardı, oturum 6 tur. Anlam Eşi'nde düzey artınca sözcükler aynı kalıyordu.
**Kök neden:** Veri tek düz listeydi; zorluk yalnız süre ve şık sayısıyla kuruldu. Havuzun kaç oturum yettiği hiç hesaplanmamıştı.
**Nasıl yakalandı:** Denetimde düzey başına uygun sözcük sayılıp oturumdaki tur sayısına bölündü.
**Düzeltme:** 558 Türkçe, 515 İngilizce sözcük; 136/144 eş, 121/125 zıt çift. Hepsi kullanım sıklığına göre üç bölümde, düzey bölümü seçer. Çeldirici aynı zorluk ve türden gelir.
**Kural:** İçerikli oyunda düzey başına "kaç oturum tekrarsız oynanır" ölçülür; zorluk yalnız süreyle artmaz.
**Koruma:** `tests/sozcuk_havuzu_test.cjs`, `tests/anlam_test.cjs` (CI: Kontroller)
**Türdeş:** Aynı depoda Anlam Eşi ve Hangisi Farklı? birlikte düzeltildi. Kasa Başı'nın 16 ürünlük listesine bakıldı: fiyatlar her turda rastgele, tekrar sorunu yok. Öteki depolarda aranmadı.
**Anahtar:** sözcük havuzu, zorluk, düzey, tekrar, wordfreq
