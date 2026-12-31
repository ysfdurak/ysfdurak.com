<!-- bolum: Ürün ve iş mantığı -->
### Kontrol listesinde olmayan maddeler sormadan kapandı, kodsuz satır maddeyi ikinci kez açtı
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz, server/servis.js (kontrolCsvIce, kontrolTanimKaydet, kontrolTanimVarsayilan), src/cekirdek/kurallar.js
**Ne oldu:** Yalnız fren maddesini gönderen istek öteki aktif maddeleri pasife aldı. Kodsuz listede aynı 6 madde 12 aktif madde oldu. "Fren" diye eklenen yeni madde `fren` kodlu emniyet maddesinin yerine geçti.
**Kök neden:** Gönderilen liste her zaman tam ve güncel sayılıyordu; kodsuz satır metinden yeni kod üretiyor, var olan maddeye bakmıyordu.
**Nasıl yakalandı:** Ortak şablon denetimi (5-03, 5-04, 27 Aralık 2026): hazır forklift listesi elle yazılıp kodsuz gönderildi.
**Düzeltme:** nabiz #103: üç yol tek kapıdan geçer (kapatmaKapisi, K2); kodsuz satır aynı metinli maddeye eşlenir, dosyanın söylemediği renk, emniyet ve arıza türü korunur; üretilen kod dolu kodu almaz.
**Kural:** Listeyi değiştiren her yol (dosya, ekran, API, hazır hâle dönüş) listede olmayanı yalnız gösterilip onaylanan anahtarla kapatır.
**Koruma:** nabiz `tests/ortak-ice-aktarma.test.js` (npm test) · ortak: yok: hangi yolun listeyi değiştirdiği kod taramasıyla ayırt edilemez.
**Türdeş:** Hazır listeye dönüş de eklenmiş maddeyi sormadan siliyordu, düzeltildi. MCP araçlarında yazma yok.
**Anahtar:** tam liste, kapanacak, kapatOnay, pasif, kodsuz, kontrol listesi, emniyet
