<!-- bolum: Arayüz -->
### Telefonda ilk iş, açılış ekranının altında kalıyor
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip `src/App.jsx` (ekip kapsamı), `src/components/QuickCreate.jsx`, `src/styles.css` (24 Aralık 2026)
**Ne oldu:** 390×800 ekranda ilk iş kartının yalnız üst kenarı görünüyordu. Ekip kapsamı, altı sekme, başlık ve hızlı ekleme kutusu ekranı dolduruyordu.
**Kök neden:** Bilgisayar düzeni telefonda alt alta dizilmişti. Sık kullanılmayan iki kutu (ekip kapsamı, hızlı ekleme ayrıntısı) hep açıktı ve her günkü işten önce geliyordu.
**Nasıl yakalandı:** Portföy denetiminde telefon görüntüsüyle.
**Düzeltme:** Telefonda hızlı ekleme tek satırlık düğme, ekip kapsamı sekmelerin başındaki süzgeç düğmesinin arkasında; seçili ekip düğmede yazar. İlk kart 532-716 piksele geldi.
**Kural:** Günlük kullanılan ekranda ilk iş ya da ilk kayıt 390×800'de kaydırmadan görünür; bu, testte koordinatla ölçülür. Kapanan süzgecin seçili değeri dışarıdan okunur.
**Koruma:** tests/e2e/smoke.mjs (PUS-05 bölümü)
**Türdeş:** Destek Merkezi (DST-09) ve İvme Durum panosu (IVM-06) aynı gün düzeltildi. Öteki iş uygulamalarına bakılmadı.
**Anahtar:** telefon, ilk ekran, hızlı ekleme, süzgeç, kaydırma, 390x800
