<!-- bolum: Ürün ve iş mantığı -->
### TARİH taşan ay ve günde sessizce boş kaldı
**Etiket:** proje=ShiftFlow · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** ShiftFlow · shiftflow/engine/expression.py _f_date
**Ne oldu:** TARİH(yıl; ay+1; 0) aralıkta boş döndü, uyarı çıkmadı.
**Kök neden:** Ay 1-12, gün 1-ay sonu dışındaysa sonuç boş yapılıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ShiftFlow#83: taşma Excel gibi gün sayısıyla çözülür, taşınan ve boş kalan satır sayılır.
**Kural:** Excel adı taşıyan işlev Excel'in sınır davranışını da taşır; taşmazsa söyler.
**Koruma:** `ShiftFlow/tests/test_tarih_tasma_ve_uslu_kod.py` (bağımsız takvim hesabıyla karşılaştırma)
**Türdeş:** Yıl, ay ve günden tarih kuran işlev arandı. `git grep -E "tanim\('DATE'|FN\.DATE ?=|def _f_date|DateSerial\("`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 8 dosya eşleşti (VBA `DateSerial`, taşmayı Excel gibi kendisi çözer) · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 2 dosya eşleşti (`Date.UTC`, taşma Power BI'daki gibi sonraki aya geçer) · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 1 dosya eşleşti (seri numarasına çevirir, 0. gün önceki ayın son günüdür; sınır dışı yıl #SAYI! verir) · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 7 dosya eşleşti (VBA `DateSerial`)
**Anahtar:** TARİH, DATE, ay sonu, taşma
