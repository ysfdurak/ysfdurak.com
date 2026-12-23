<!-- bolum: Arayüz -->
### Tanımlar sayfası boş açılıyordu: ortak dosya yalnız ana sayfaya eklenmişti
**Etiket:** proje=ariza-defteri · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=hepsi
**Nerede:** Arıza Defteri `web/tanimlar.html`
**Ne oldu:** Tanımlar sayfası "OrtakMetin is not defined" hatasıyla boş açılıyordu; ekipman, arıza türü ve kişi tanımlanamıyordu.
**Kök neden:** Ortak arama ve zaman parçaları `index.html`'e eklendi, ikinci sayfaya eklenmedi. Ekran testi o sayfayı açıyor ama listenin dolu olduğuna bakmıyordu.
**Nasıl yakalandı:** Portföy denetiminde bütün sayfalar tarayıcıda açılıp hata günlüğü okundu.
**Düzeltme:** Üç ortak betik sayfaya eklendi (ariza-defteri PR #67).
**Kural:** Ortak parça bir betiğe girince o betiği yükleyen bütün sayfalara eklenir. Sayfa testi yalnız açılmaya değil içeriğin sayısına bakar.
**Koruma:** `tara.py` → `ortak-betik-eksik` (bütün depolar) ve Arıza Defteri `tests/sayfa-betikleri.test.js`, `tests/tarayici/duman_test.py`.
**Türdeş:** Yeni kural 35 depoda koşuldu; başka eksik sayfa yok.
**Anahtar:** OrtakMetin, ReferenceError, script, tanimlar.html, ortak çatı
