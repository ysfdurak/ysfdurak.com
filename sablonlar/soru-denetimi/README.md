# Soru denetimi

Konuyu bilmeyen birinin, yalnız şıkların uzunluğuna, noktalamasına ve sözcüklerine bakarak kaç soruyu bildiğini ölçer.

- `topla.cjs`: `topla([dosyalar])` içerik dosyalarındaki çoktan seçmeli soruları bulur.
- `kor-cozucu.cjs`: `olc(sorular)` oranı, `yaz(ad, sonuç)` tek satırlık özeti verir. Beş parçalı çapraz sınama kullanır; bağımlılığı yoktur.

Depoya `tests/soru/` altına kopyalanır; örnek çağrı `kesit-excel/tests/soru-denetimi.cjs`. Sınır bugünkü ölçümün biraz üstüne konur. Test kırmızıysa sınır yükseltilmez, çıktıdaki sorular düzeltilir.

Sonuç şansa ne kadar yakınsa soru o kadar bilgi ölçer. Doğru cevap kendi konusunun sözcüklerini taşıdığı için şansa tam inmesi beklenmez.
