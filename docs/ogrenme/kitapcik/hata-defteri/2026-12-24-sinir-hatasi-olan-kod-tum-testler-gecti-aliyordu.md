<!-- bolum: Ürün ve iş mantığı -->
### Sınır hatası olan kod "Tüm testler geçti" alıyordu
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · ders, pratik ve sınav görevlerinin testleri (`kaynak/`) (24 Aralık 2026)
**Ne oldu:** "500 ve üzeri" isteyen görevde `> 500` yazan kod geçti.
**Kök neden:** Testler sınırın iki yanındaki değerleri deniyor, sınırın kendisini denemiyordu. Bunu ölçen bir denetim yoktu.
**Nasıl yakalandı:** Çözümdeki işareti bir kaydırıp (`>=` → `>`) görevin kendi testlerini koşarak. 781 görevde 1.473 kaydırmanın 740'ı geçiyordu.
**Düzeltme:** 186 göreve sınır değeriyle test. Yakalanan kaydırma 733'ten 986'ya çıktı.
**Kural:** Test yazarken metindeki her "ve üzeri, en az, aşan, altında" için tam o sayı denenir. Metin sınırı söylemiyorsa test yazılmaz: iki okunuş da doğrudur. Ondalıklı sınırda makinede tam yazılabilen sayı seçilir (0,5 ya da 0,25; 0,1 değil).
**Koruma:** `kesit-python/tools/sinir.py` ve `kesit-python/tools/sinir_acik.json` (CI: `icerik-denetimi.yml`). Listede olmayan yeni açık kırmızı yapar; ters yazılmış 1.315 doğru kodun da geçtiğine bakar.
**Türdeş:** Kesit SQL KSQ-01 ile düzeltildi. Metnin içindeki SQL ve `df.query("x >= 5")` gibi yazılar taranmıyor. Kesit Excel'de `esik.js` var; oraya bakmadım.
**Anahtar:** sınır, büyük eşit, mutasyon testi, zayıf test, yanlış cevap doğru
