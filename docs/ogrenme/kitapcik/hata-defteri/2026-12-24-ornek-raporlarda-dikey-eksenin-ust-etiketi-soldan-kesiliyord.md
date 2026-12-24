<!-- bolum: Belge ve içerik doğruluğu -->
### Örnek raporlarda dikey eksenin üst etiketi soldan kesiliyordu
**Etiket:** proje=kesit-powerbi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-powerbi, kaynak dalı `app/viz.js` (sütun, çizgi, alan, şelale, dağılım grafikleri) (24 Aralık 2026)
**Ne oldu:** "100,0 B ₺" ekranda "00,0 B ₺" görünüyordu: 24 raporun 11'inde, hem bilgisayarda hem telefonda.
**Kök neden:** Sol pay sabit 52 pikseldi; etiket uzunluğu hesaba katılmıyordu. Daha önce tek görsel için elle genişletilmişti, ötekilere bakılmamıştı.
**Nasıl yakalandı:** Kitapçık için ekran görüntüsü alınırken göze çarptı; sonra bütün raporlarda etiketlerin sol kenarı ölçüldü.
**Düzeltme:** Sol pay en uzun etikete göre hesaplanıyor. 644 etikette kesik 0.
**Kural:** Metin taşıyan boşluk sabit yazılmaz. Bir grafikte bulunan taşma aynı çizim koduyla çizilen hepsinde ölçülür.
**Koruma:** kesit-powerbi `tests/tarayici_on_test.py` (bütün örnek raporlar)
**Türdeş:** Yalnız kesit-powerbi `viz.js` içindeki beş grafik türüne bakıldı. kesit-excel grafiklerinde 30 derste 455 etiket ölçüldü, kesik yok (kısaltılmış sayı yazıyor).
**Anahtar:** grafik, eksen, kesik etiket, sabit piksel
