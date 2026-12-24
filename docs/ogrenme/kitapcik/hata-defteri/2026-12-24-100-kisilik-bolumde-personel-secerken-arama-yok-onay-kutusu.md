<!-- bolum: Arayüz -->
### 100 kişilik bölümde personel seçerken arama yok, onay kutusu eziliyor
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi `app/support-form.tsx`, `app/globals.css` (24 Aralık 2026)
**Ne oldu:** 108 kişilik bölümde 108 kutu alt alta geliyordu. Seçilen kişinin onay kutusu 1280 pikselde 0,3 piksele sıkışıyordu.
**Kök neden:** Form küçük örnek veriyle (bölümde birkaç kişi) tasarlanmıştı. Onay kutusuna sabit genişlik verilmediği için esnek satır onu sıfıra kadar küçültebiliyordu.
**Nasıl yakalandı:** Denetimde bölüm 108 kişiye çıkarıldı ve kutu ölçüldü.
**Düzeltme:** Ad/sicil araması, seçilenler üstte, kutuya sabit 18 piksel, etikete en az 170 piksel yer.
**Kural:** Kişi ya da kayıt seçtiren her liste 100+ satırla denenir; esnek satırdaki onay kutusu ve simge `flex:0 0 <boy>` alır.
**Koruma:** tests/personel-secici.test.mjs, tests/yuk/test_senaryo.py (test_kalabalik_bolumde_personel_arama)
**Türdeş:** Aynı depoda `app/dept-picker.tsx`: arama zaten var. `app/bulk.tsx` › "Kişileri sabitle" kutusunda aynı eksik vardı, aynı parçayla düzeltildi.
**Anahtar:** kalabalık liste, arama, onay kutusu, flex, küçülme
