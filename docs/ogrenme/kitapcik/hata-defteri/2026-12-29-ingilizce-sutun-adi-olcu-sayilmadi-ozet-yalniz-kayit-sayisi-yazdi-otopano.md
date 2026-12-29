<!-- bolum: Ürün ve iş mantığı -->
### İngilizce sütun adı ölçü sayılmadı, özet yalnız kayıt sayısını yazdı (Otopano)
**Etiket:** proje=otopano · tarih=2026-12-29 · ciddiyet=yuksek · bulan=ci-test · uygulanir=hepsi
**Nerede:** otopano · `html/src/data.js` `MEASURE_PREFIX`, `excel/src/Otopano.vba` `IsMeasureName`
**Ne oldu:** Aynı tablo Türkçe başlıkla "31,1 bin koli", İngilizce başlıkla (Cartons, Pallets) yalnız "8 records" diye özetleniyordu. Değer tek başına yetmeyince karar sütun adına kalıyor, ad listesinde koli ve palet var ama İngilizceleri yoktu.
**Kök neden:** İngilizce sürüm yapılırken arayüz çevrildi, verinin adını tanıyan sözlük aynı elden geçirilmedi. Otopano'da ortak ekran testi yoktu; TR ve EN sayılarını karşılaştıran bir denetim koşmuyordu.
**Nasıl yakalandı:** Haftalık taramanın "ortak ekran testi yok" bulgusu kapatılırken yazılan testin TR = EN bölümü ilk koşuda buldu.
**Düzeltme:** Listedeki Türkçe adların İngilizceleri web sürümüne ve eklentiye birlikte eklendi.
**Kural:** İngilizce sürüm çıkarken yalnız arayüz değil, veriyi adından tanıyan sözlükler de iki dilde tamamlanır; aynı örnek iki dilde aynı sayıları vermeli.
**Koruma:** otopano `tests/ekran/ekran.json` (dört örnek, TR = EN). ortak: `sablonlar/ekran-testleri/ekran_testleri.py` "dil" bölümü.
**Türdeş:** Sütun adından anlam çıkaran öteki projelerden Kıyas, ShiftFlow ve Bütçe'de ortak testin TR = EN bölümü, Sırdaş ve Sentetik'te kendi testleri aynı sonucu iki dilde karşılaştırıyor.
**Anahtar:** İngilizce başlık, ölçü sütunu, sözlük, TR = EN
