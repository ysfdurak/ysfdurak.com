<!-- bolum: Ürün ve iş mantığı -->
### WDL bitiş noktasına yol yokken toplam mesafeyi 0 metre gösteriyordu
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-29 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** warehouse-decision-lab 0.1.0, `src/core/routing.js` (`finish`), `src/core/picking.js` (`nearestTour`, `sequenceTour`)
**Ne oldu:** Örnek depoya ana ağa bağlanmamış bir koridor ve yanına paketleme alanı eklenip toplama bitişi oraya alındı. 200 siparişte 642 satır "bulundu" sayıldı, mesafe S-şekli, esnek S, en büyük boşluk ve "en iyisini seç" yöntemlerinde 0 m, en yakın lokasyonda 13.166 m çıktı (bitiş sevkiyatken 21.663 m). Ulaşılamayan yer en iyi seçenek gibi görünür. Plan doğrulaması kopuk koridoru uyarı olarak yazıyor, ama simülasyon sonucu bunu söylemiyor.
**Kök neden:** Sonsuz mesafe toplama girerken 0'a çevriliyor. Hesap `unreachableEnd` işaretini döndürüyor, işareti okuyan hiçbir yer yok.
**Nasıl yakalandı:** Dış incelemenin "bağlantısız koridor" maddesi (WDL-01) çekirdekte denenince. Var olan test yalnız ulaşılamayan ürünü deniyordu, ulaşılamayan bitişi değil.
**Düzeltme:** warehouse-decision-lab #50 (0.1.1, R7.33): sonsuz mesafe 0 yapılmaz; simülasyon sonuç vermez, hangi noktanın kopuk olduğunu ve ne yapılacağını yazar. Kopuk başlangıçta ileti SKU kodunu değil başlangıcı gösterir. Tipin ya da bölgenin kendi başlangıcından ulaşılamayan satır bulunamayan sayılır.
**Kural:** Hesaplanamayan değer 0 yazılmaz; sonuç "hesaplanamadı" olur ve nedeni aynı ekranda yazar. Çekirdeğin döndürdüğü her uyarı işaretini okuyan bir ekran ve bir test bulunur.
**Koruma:** `warehouse-decision-lab/tests/unit.test.js` ("R7.33 kopuk bitiş ya da başlangıç") kayıtlı bütün rota yöntemlerini dener, yeni eklenen yöntem de kendiliğinden girer; `warehouse-decision-lab/tests/ui_smoke.py` ekranda iletiyi ve sonucun çıkmadığını denetler.
**Türdeş:** Sonsuzu 0'a çeviren kalıp indirilmiş 19 depoda arandı (Sorter Studio, Emanet, Kalkan, Duruş ve gizli depolar dışında); mesafe ya da süre toplamında yalnız WDL'de üç yerde bulundu. Termin ve Video İş Etüdü'ndeki eşleşmeler boş form alanı ve bekleme varsayılanı.
**Anahtar:** ulaşılamayan, kopuk koridor, unreachableEnd, isFinite, 0 metre, rota, bitiş noktası
