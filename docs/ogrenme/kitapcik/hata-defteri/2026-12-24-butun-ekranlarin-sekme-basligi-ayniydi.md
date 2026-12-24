<!-- bolum: Arayüz -->
### Bütün ekranların sekme başlığı aynıydı
**Etiket:** proje=zimmet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** zimmet · `web/app.js` `yonlendir()` (24 Aralık 2026)
**Ne oldu:** Her sayfada sekmede "Zimmet · Paylaşımlı ekipman…" yazıyordu.
**Kök neden:** Tek sayfalı uygulamada başlık yalnız index.html'den geliyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: gezilen sayfaların başlığı listelendi.
**Düzeltme:** Sayfa değişince başlık "<sayfa> · Zimmet" olur (0.6.1).
**Kural:** Tek sayfalı uygulamada her ekran sekme adını kendisi yazar.
**Koruma:** zimmet `tests/tarayici/duman_test.py` (her sayfada sekme adı)
**Türdeş:** kalkan (vardı). Nabız ve Emanet'e bu işte bakılmadı.
**Anahtar:** document.title, sekme adı, erişilebilirlik
