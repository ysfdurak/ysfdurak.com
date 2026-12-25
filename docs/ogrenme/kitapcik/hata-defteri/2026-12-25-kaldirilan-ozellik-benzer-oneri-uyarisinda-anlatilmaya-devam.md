<!-- bolum: Belge ve içerik doğruluğu -->
### Kaldırılan özellik benzer öneri uyarısında anlatılmaya devam ediyordu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-25 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen `app/similar-panel.tsx`, `lib/i18n/en.json` (25 Aralık 2026)
**Ne oldu:** Öneri yazarken çıkan benzer öneri uyarısı "aynı fikirse onu destekleyebilirsin" diyordu. Fikre destek 18 Aralık 2026'da kaldırıldığı için kullanıcının basacağı bir düğme yoktu.
**Kök neden:** Özellik kaldırılırken düğmesi ve komutu silindi, ondan söz eden başka ekranlardaki metinler aranmadı.
**Nasıl yakalandı:** Kör test senaryoları hazırlanırken ekran metinleri komut listesiyle karşılaştırıldı.
**Düzeltme:** Metin iki dilde "yeniden göndermene gerek yok" oldu; ivme #125 ("Sıradaki sürüm" taslak PR'ı).
**Kural:** Özellik kaldırılınca adı ve fiili (destek, destekle, support) bütün arayüz metinlerinde ve çeviri sözlüğünde aranır.
**Koruma:** tests/kor-test-saha.test.ts · ortak: yok: kaldırılan özelliğin adı her projede farklı, ortak kural hangi kelimeyi arayacağını bilemez
**Türdeş:** Fikre destek yalnız İvme'de vardı; öteki projelerde kaldırılan özelliklerin metinleri bu işte taranmadı.
**Anahtar:** kaldırılan özellik, eski metin, fikre destek, benzer öneri, arayüz metni
