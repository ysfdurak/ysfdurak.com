<!-- bolum: Arayüz -->
### Kısa ekranda sol menü kaymadı, çıkış ve dil düğmesine ulaşılamadı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `app/globals.css` .sidebar, `app/uygulama.tsx` (29 Aralık 2026)
**Ne oldu:** 786 px yükseklikte yöneticinin menüsü 1039 px'ti ve kaymıyordu. Çıkış yapılamadı; İngilizceye geçen Türkçeye dönemedi.
**Kök neden:** Sabit konumlu menüde yükseklik taşması için kayma yoktu; mobil menüye eklenmiş, masaüstüne eklenmemişti. Ekran testleri 900 px ve üstü yükseklikte bakıyordu.
**Nasıl yakalandı:** Kör testte kullanıcı çıkış yapamayınca.
**Düzeltme:** Menü kendi içinde kayar; ad, çıkış ve dil düğmesi altta sabit kalır; kısa ekranda aralıklar daralır.
**Kural:** Sabit konumlu menü ve panel kendi içinde kayar. Ekran testi en az bir kısa ekranla (1366×620) ve menüsü en uzun rolle koşar; düğmenin var olması değil, basılabilir olması denetlenir.
**Koruma:** ivme-oneri-kaizen `tests/ekran/kor_test_acil.py` (8 rol, 4 ekran boyu; CI). ortak: yok: menü öğeleri ve roller projeye özgü.
**Türdeş:** destek-merkezi ve pusula'da menü zaten kayıyor. Sabit yan menüsü olan başka VPS projesi yok (29 Aralık 2026).
**Anahtar:** sidebar, position fixed, overflow, kısa ekran, çıkış
