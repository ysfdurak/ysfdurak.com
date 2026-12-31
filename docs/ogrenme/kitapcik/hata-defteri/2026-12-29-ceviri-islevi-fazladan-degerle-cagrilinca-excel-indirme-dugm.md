<!-- bolum: Arayüz -->
### Çeviri işlevi fazladan değerle çağrılınca Excel indirme düğmesi sessizce çalışmadı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `lib/xlsx.ts`, "Sıradaki sürüm" dalı; yayına çıkmadı
**Ne oldu:** Öneriler ekranındaki Excel düğmesine basınca dosya inmedi, ekranda da ileti çıkmadı.
**Kök neden:** Notlar `notlar.map(cevir)` ile çevriliyordu. `Array.map` ikinci değer olarak sıra numarasını da verir; gerçek çeviri işlevi onu değişken listesi sandı ve hata verdi. Birim testi tek değerli sahte çevirici kullandığı için yeşildi.
**Nasıl yakalandı:** Bütün akışı tarayıcıda gezen yeni ekran testi dosyayı indirmeye çalışınca.
**Düzeltme:** `notlar.map((x) => cevir(x))`; birim testi çeviricinin tek değerle çağrıldığını da denetler.
**Kural:** İsteğe bağlı değer alan işlev `map` içine doğrudan verilmez. İndirme düğmesi birim testiyle değil, tarayıcıda dosya indirilerek denenir.
**Koruma:** `ivme-oneri-kaizen/tests/ekran/kararlar_testi.py` (gerçek indirme) ve `tests/xlsx.test.ts` (test iş akışı, her PR). ortak: yok: indirme düğmeleri projeden projeye değişiyor, her projenin kendi ekran testi dener.
**Türdeş:** Envanterdeki 34 depoda `map(__)` ve benzeri kalıp arandı, başka örnek yok. unite-atolyesi, istatistik, sorter-studio ve yapilacaklar bu oturumdan okunamadı.
**Anahtar:** map, çeviri, xlsx, indirme, sahte işlev
