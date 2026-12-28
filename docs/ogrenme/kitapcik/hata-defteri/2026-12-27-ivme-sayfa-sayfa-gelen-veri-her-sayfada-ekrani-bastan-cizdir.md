<!-- bolum: Arayüz -->
### İvme: sayfa sayfa gelen veri her sayfada ekranı baştan çizdirdi, kısa kayıtta ret gerekçesi kayboldu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=worker
**Nerede:** ivme-oneri-kaizen › `app/use-arsiv.tsx`, `lib/veri/arsiv.ts` › `kisaKayit`
**Ne oldu:** Eski kayıtlar parça parça gelirken Raporlar ekranı her parçada bütün hesabı yeniden yaptı: 100.000 öneride 88 sn. Listeye gönderilen kısa kayıtta da ret gerekçesinin açıklaması kaybolmuştu; birim testleri yeşildi.
**Kök neden:** Her sayfa ekran durumuna eklendiği için iş, sayfa sayısı × büyüyen liste kadar arttı. Kısa kayıtta hangi alanların listede göründüğü tahminle seçilmişti.
**Nasıl yakalandı:** Aynı veriyle iki yolu (hepsi tek seferde, sayfa sayfa) tarayıcıda açıp ekran metinlerini karşılaştırınca; süre gerçek tarayıcıda ölçülünce.
**Düzeltme:** ivme-oneri-kaizen#133: sayfalar biriktirilir, ekran bir kez çizilir, ilerleme çubuğu ayrı güncellenir (13 sn); kısa kayıt son işlemi ve ret gerekçesini taşır.
**Kural:** Bir yükleme yolu hızlandırılınca eski yolla yan yana açılır, her roldeki ekran metni karşılaştırılır. Parça parça gelen veri ekrana parça parça işlenmez.
**Koruma:** ivme-oneri-kaizen › `tests/ekran/arsiv_testi.py` (her PR, dört rol, ekran metni birebir aynı olmalı).
**Türdeş:** 20 deponun kodunda sunucudan sayfa sayfa veri çekip biriktiren başka ekran arandı, bulunmadı.
**Anahtar:** sayfalama, arşiv, yeniden çizim, kısa kayıt, ret gerekçesi, karşılaştırma testi, büyük veri, ivme
