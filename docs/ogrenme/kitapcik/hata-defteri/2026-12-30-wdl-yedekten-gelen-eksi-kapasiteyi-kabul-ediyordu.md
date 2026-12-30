<!-- bolum: Ürün ve iş mantığı -->
### WDL yedekten gelen eksi kapasiteyi kabul ediyordu, toplam −16.050 çıkıyordu
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** warehouse-decision-lab 0.1.2 · `src/core/serialization.js` (`checkPlan`), `src/core/capacity.js` (`check`)
**Ne oldu:** Taşıyıcı sayısı −5 olan plan yedeği açıldı ve örnek planda toplam kapasite −16.050 göründü. `1e999` sonsuz kapasite, metin değer ise uç uca eklenmiş yazı verdi.
**Kök neden:** Kapasite yalnız ekrandaki kutudan girilirken denetleniyordu; yedek yükleme kimlik, ölçü ve nesne tipine bakıyor, kapasiteye bakmıyordu.
**Nasıl yakalandı:** Dış raporun "Infinity kabul ediliyor" maddesi denenirken: ekranda yazılamıyor, yedekten geçiyordu.
**Düzeltme:** warehouse-decision-lab #54: dört düzey de yedek açılırken ekrandaki kuralla denetlenir, bozuksa yeri söylenir.
**Kural:** Bir değerin girdiği her kapı (ekran, yedek, içe aktarma, MCP) aynı denetim işlevinden geçer; denetim ekran koduna değil çekirdeğe yazılır.
**Koruma:** `warehouse-decision-lab/tests/unit.test.js` ("yedek yükleme: bozuk kapasite dört düzeyde de reddedilir").
**Türdeş:** WDL'nin plan yedeği ve tam yedeği aynı işlevden geçiyor. Yedek açan öteki projelerde sayı alanlarının denetimi bu turda sınanmadı (Sorter Studio, Duruş, Kalkan): açık.
**Anahtar:** yedek, geri yükleme, kapasite, eksi değer, Infinity, 1e999, checkPlan
