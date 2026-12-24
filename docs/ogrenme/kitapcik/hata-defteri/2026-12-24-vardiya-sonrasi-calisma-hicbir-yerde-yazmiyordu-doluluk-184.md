<!-- bolum: Ürün ve iş mantığı -->
### Vardiya sonrası çalışma hiçbir yerde yazmıyordu, doluluk %184 görünüyordu
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** WDL › Uçtan uca gün (24 Aralık 2026)
**Ne oldu:** Tek ayrıştırma istasyonu vardiyadan sonra 9 saat çalışıyor, ekran bunu söylemiyor, doluluk %100'ü aşıyordu.
**Kök neden:** Çalışılan saat vardiya süresine bölünmüş, vardiya sonrası ayrılmamıştı.
**Nasıl yakalandı:** Alan uzmanı gözü: %100'ü aşan doluluk sorusu.
**Düzeltme:** Fazla mesai ayrı yazılır; doluluk yalnız vardiya içinden (kullanıcı kararı, R24.16).
**Kural:** Oran %100'ü aşıyorsa pay ile payda aynı süreyi ölçmüyordur; test sınırı denetler.
**Koruma:** `warehouse-decision-lab` tests/unit.test.js "uçtan uca gün R24.16".
**Türdeş:** Operatör iş yükü çalışması ayrı bir tablo; bakılmadı.
**Anahtar:** doluluk, fazla mesai, vardiya sonu
