<!-- bolum: Ürün ve iş mantığı -->
### Resmî tatiller iş günü sayılıyor, sonuç bunu söylemiyor
**Etiket:** proje=termin-olasiligi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** termin-olasiligi sonuç ekranı, `src/cekirdek/takvim.ts`, hazır örnekler, MCP bitis_olasiligi (24 Aralık 2026)
**Ne oldu:** 28 Aralık 2026 başlangıçlı 40 iş günlük proje 19 Şubat 2027 çıkıyordu; 1 Ocak iş günü sayılmıştı.
**Kök neden:** Tatil isteğe bağlı bir ayardı; girilmediğinde hesabın varsayımı sonucun yanında yazmıyordu. Bayram tarihleri kodda yoktu.
**Nasıl yakalandı:** Denetimde iş günü sayısı takvimle elle sayıldı.
**Düzeltme:** Sonuç başlığı girilmemiş hafta içi tatilleri tarihiyle sayar, "Tatilleri çıkar" düğmesi ekler; bayramlar 2026–2030 Diyanet listesinden; örnekler tatilli gelir; MCP aynı günleri döner.
**Kural:** Sonucu değiştiren ve girilmemiş bir varsayım, sonucun yanında söylenir ve oradan düzeltilebilir.
**Koruma:** tests/resmi-tatil.test.ts, tests/sunucu.test.ts, tests/e2e/gezinti.py
**Türdeş:** Aynı depoda web sonuç ekranı, ayar düğmesi, Nasıl hesaplandı metni ve MCP birlikte düzeltildi. Tarih kaynağı Sentetik Veri Atölyesi web/js/takvim.js ile karşılaştırıldı: 2026–2030 aynı.
**Anahtar:** resmî tatil, bayram, iş günü, varsayım, termin
