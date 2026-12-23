<!-- bolum: Belge ve içerik doğruluğu -->
### Üst üste aleyhte ay gerçek Excel'de hep sıfırdı
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe Sapma Power Query şablonu, `tools/pq_sablon.py`, `_Kalem` sayfası AF sütunu (23 Aralık 2026)
**Ne oldu:** "Üst üste aleyhte ay" gerçek Excel'de her kalemde 0 çıkıyordu; özet de "3 ay üst üste aşan kalem yok" diyordu. LibreOffice'te 12 kalem vardı.
**Kök neden:** Formül `SUMPRODUCT(MAX(dizi))` biçimindeydi. LibreOffice içteki MAX'ı dizi olarak hesaplıyor, Excel dosyadan gelen formülde hesaplamıyor. Python karşılaştırması LibreOffice'in hesabıyla yapıldığı için fark görünmedi.
**Nasıl yakalandı:** Yeni özet gerçek Excel'de açılınca LibreOffice görüntüsündeki sayıyla karşılaştırıldı.
**Düzeltme:** Hücreye dizi formülü yazılıyor (Bütçe #68). Gerçek Excel'in hesapladığı 114.080 hücre LibreOffice ile karşılaştırıldı, fark 0.
**Kural:** Python'dan yazılan ve içinde dizi üstünde MAX, MIN ya da IF olan formül dizi formülü olarak yazılır. Dosya formülünün doğruluğu gerçek Excel'in hesabıyla da bir kez karşılaştırılır.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_powerquery.py` (AF sütunu dizi formülü mü) ve `araclar/guvenlik/tara.py` › `dizi-formulu` kuralı (bütün depolarda SUMPRODUCT içinde dizi MAX/MIN).
**Türdeş:** Tarama kuralı yerel kopyası olan bütün depolarda koştu, başka örnek yok.
**Anahtar:** SUMPRODUCT, MAX, dizi formülü, ArrayFormula, openpyxl, LibreOffice farkı, sessiz yanlış sonuç
