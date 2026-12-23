# Soru denetimi

Konuyu bilmeyen birinin, yalnız şıkların uzunluğuna, noktalamasına ve sözcüklerine bakarak kaç soruyu bildiğini ölçer.

- `topla.cjs`: `topla([dosyalar])` içerik dosyalarındaki çoktan seçmeli soruları bulur.
- `imza.cjs`: `imza(sorular)` yalnız yanlışlarda ya da yalnız doğrularda toplanan sözcükleri ve dolgu şıklı soruları listeler. Çözücü "kaç", bu dosya "neden" der.
- `kor-cozucu.cjs`: `olc(sorular)` oranı, `yaz(ad, sonuç)` tek satırlık özeti verir. Beş parçalı çapraz sınama kullanır; bağımlılığı yoktur.

Depoya `tests/soru/` altına kopyalanır; örnek çağrı `kesit-excel/tests/soru-denetimi.cjs`. Sınır bugünkü ölçümün biraz üstüne konur. Test kırmızıysa sınır yükseltilmez, çıktıdaki sorular düzeltilir.

Sonuç şansa ne kadar yakınsa soru o kadar bilgi ölçer. Doğru cevap kendi konusunun sözcüklerini taşıdığı için şansa tam inmesi beklenmez.

Oran birkaç karışımın ortalamasıdır: 400'den az soruda 11, daha çoğunda 3 kez. Tek karışım küçük bankada ±5 puan oynuyordu.

## Soru yazarken

Kurallar tek yerde: [`docs/SORU_YAZMA_KURALLARI.md`](../../docs/SORU_YAZMA_KURALLARI.md). İlk sorudan önce okunur.

Yayından önce kör çözücü CI'da koşar, ardından bankadan rastgele 25 soru gözle okunur.
