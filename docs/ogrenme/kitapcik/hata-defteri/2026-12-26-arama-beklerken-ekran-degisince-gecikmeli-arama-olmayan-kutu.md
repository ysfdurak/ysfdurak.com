<!-- bolum: Arayüz -->
### Arama beklerken ekran değişince gecikmeli arama olmayan kutuyu okudu
**Etiket:** proje=emanet · tarih=2026-12-26 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=vps, worker, statik
**Nerede:** `web/app.js` (`CIZ.kartlar`, `yukle`)
**Ne oldu:** Çözüm notlarında arama yazıp 300 ms dolmadan başka ekrana geçince konsola "Cannot read properties of null (reading 'value')" düşüyordu; kullanıcıya görünen etkisi yok.
**Kök neden:** Gecikmeli işlev çalışırken ekranın hâlâ açık olup olmadığına bakmıyordu. Çağrı ekranında aynı koruma vardı (`canli()`), bu ekrana konmamıştı.
**Nasıl yakalandı:** Haftalık hoyrat testi, tohum 20261226; aynı tohum hatayı her seferinde tekrarladı, yığın satırı yeri gösterdi.
**Düzeltme:** emanet#102 (Sıradaki sürüm): ekran değiştiyse arama koşmaz.
**Kural:** `setTimeout` ile geciken ekran işlevi önce ekranının açık olduğuna bakar.
**Koruma:** emanet `tests/test_ekran_yarisi.py::test_arama_beklerken_ekran_degisince_hata_dusmez`; ortak: hoyrat testi her projede haftalık koşar.
**Türdeş:** Emanet'te gecikmeli beş işlev var; öteki dördü ekran denetimli ya da ekrandan bağımsız.
**Anahtar:** debounce, setTimeout, null, ekran değişimi, hoyrat, emanet
