<!-- bolum: Ürün ve iş mantığı -->
### Sondaki boş hücresi yazılmamış sağlam liste reddedildi
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz, server/servis.js (kontrolCsvIce); ortak şablon talimatının K1 kuralı
**Ne oldu:** 25 satırlık sağlam listede 17. satırdan sonra sondaki ayraçlar yoktu (Excel böyle yazabilir); dosyanın tamamı 400 aldı. Ana dal alıyordu. Kodu değişmiş ama metni aynı liste de maddeleri ikiye katlıyordu.
**Kök neden:** Okuma kapısı, kapatmayı korumak için bütün yazmayı durduruyordu; "doldurulan" satır da kuşkulu sayılıyordu.
**Nasıl yakalandı:** Altıncı tur denetimi (6-04, 6-05): Excel'in 16 satır düzeniyle dosya.
**Düzeltme:** nabiz #103: eksik son hücre doldurulur ve tek satırda söylenir; bozuk satır yalnız kendisini ve kapatma adımını durdurur; aynı metinli kullanımdaki madde eşleşir.
**Kural:** Koruma yalnız koruduğu adımı durdurur: okuma kuşkusu kapatmayı engeller, sağlam satırların eklenmesini değil.
**Koruma:** nabiz `tests/ortak-ice-aktarma.test.js` "6-04", "6-05" · `ariza-defteri/tests/zor-veri.test.js` "6-04" (npm test) · ortak: yok: şablon talimatı ayrıca güncellenecek.
**Türdeş:** Arıza Defteri'nin üç içe aktarması aynı dosya düzeniyle sınandı, uyarıyla alıyor.
**Anahtar:** Excel, 16 satır, sondaki ayraç, doldurulan, K1, kod değişti
