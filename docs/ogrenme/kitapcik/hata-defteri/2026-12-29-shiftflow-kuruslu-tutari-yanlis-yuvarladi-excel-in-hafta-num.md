<!-- bolum: Ürün ve iş mantığı -->
### ShiftFlow kuruşlu tutarı yanlış yuvarladı, Excel'in hafta numarasını sessizce değiştirdi
**Etiket:** proje=ShiftFlow · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow `shiftflow/engine/expression.py` (YUVARLA ailesi, HAFTASAY, HAFTANINGÜNÜ), `shiftflow/engine/excel_formula.py`
**Ne oldu:** `AŞAĞIYUVARLA(2,30; 2)` 2,29, `YUKARIYUVARLA(1,10; 2)` 1,11 veriyordu. Excel'den yapıştırılan `=HAFTASAY(A2)` uyarısız ISO haftasına çevriliyordu (1 Ocak 2027: Excel 1, ShiftFlow 53).
**Kök neden:** 2,30 × 100 kayan noktada 229,99999999999997 eder ve olduğu gibi taban alınıyordu. Hafta işlevinde Türkçe ad aynı diye davranış da aynı sayılmıştı.
**Nasıl yakalandı:** Excel adını taşıyan 58 formül, 400 satırlık rastgele veriyle LibreOffice'e karşı koşuldu; kuruşlu tutarlar bilerek kondu.
**Düzeltme:** ShiftFlow #76: ölçeklenen sayı 15 anlamlı basamağa indirilip yuvarlanır; hafta formülü türüyle çevrilir, tanınmayan tür hata verir.
**Kural:** Excel'in adını taşıyan işlev Excel'in sonucunu verir; ayrılıyorsa çeviride uyarır. Taban ya da tavan alınmadan önce ölçeklenen sayı temizlenir.
**Koruma:** `ShiftFlow/tests/test_yuvarlama_excel.py`, `ShiftFlow/tests/test_hafta_excel.py` (CI: `pytest`). ortak: yok: her projenin yuvarlaması kendi dilinde ve yerinde.
**Türdeş:** Excel adlı yuvarlaması olan Otopano (`tools.js`) ve Kesit Excel (`yuvarlaYon`) bu temizliği zaten yapıyor. Kıyas, Sentetik Veri ve Video Zaman Etüdü'nde bu adla işlev yok.
**Anahtar:** ROUNDDOWN, ROUNDUP, ROUND, WEEKNUM, HAFTASAY, kayan nokta, kuruş, ISO hafta
