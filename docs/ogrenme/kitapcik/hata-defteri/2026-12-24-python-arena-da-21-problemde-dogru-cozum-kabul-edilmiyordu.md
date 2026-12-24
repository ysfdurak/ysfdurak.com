<!-- bolum: Ürün ve iş mantığı -->
### Python Arena'da 21 problemde doğru çözüm kabul edilmiyordu
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · `kaynak/pyworker.js` › `_PPOut`, `kaynak/app2.js` › `caseList` (24 Aralık 2026)
**Ne oldu:** Uygulamanın kendi çözümü bile "6/7, 9/10 puan" aldı (a-022, gerçek tarayıcıda görüldü). 26 gizli test etkileniyordu.
**Kök neden:** Büyük girdili gizli testin girdisini motorda bir üreteç yazıyor. Ekrana sığmayan çıktıyı 2 milyon karakterde kesen koruma üretecin çıktısını da kesiyor, sonuna "burada kesildi" yazıyordu; girdi bozuluyordu. Koruma 2 Kasım'da motor Web Worker'a taşınırken geldi.
**Nasıl yakalandı:** Pyodide yükseltmesi denenirken bütün arena iki motorda koştu; aynı testler ikisinde de düştü.
**Düzeltme:** Üreteç çalıştırmasında kesme kapalı (`tam: true`). Öğrencinin kodunda kesme duruyor.
**Kural:** Ekran için konan sınır, çıktısı başka adımın girdisi olan çalıştırmaya uygulanmaz. İçerik yalnız masaüstü Python'da değil, öğrencinin kullandığı motorda da denetlenir.
**Koruma:** `icerik-denetimi.yml` › `motor` işi: bütün arena Pyodide'da (`kesit-python/tools/pyodide_verify.mjs`)
**Türdeş:** `E.run` çağrıları içinde çıktısı girdi olan tek yer burası.
**Anahtar:** arena, gizli test, çıktı kesme, Pyodide, doğru cevap reddi
