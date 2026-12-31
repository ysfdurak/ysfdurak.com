<!-- bolum: Sunucu, yük ve yayın -->
### İvme: rastgele kullanım testi menü çizilmeden tıklayınca sağlam kodda kırmızı oldu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-26 · ciddiyet=dusuk · bulan=ci-test · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen › `tests/ekran/ekran.json` (23 adım)
**Ne oldu:** Rastgele kullanım bölümü CI'da "Page.evaluate: Cannot read properties of null (reading 'click')" ile iki ekrana ulaşamadı ve kırmızı bitti. Aynı tohum yerelde bu hatayı vermedi.
**Kök neden:** Adımlar `document.querySelector('[data-ekran=new]').click()` ile menüyü beklemeden tıklıyordu; yavaş CI makinesinde menü henüz çizilmemiş olmalı. Neden iletiden ve koddan çıkarıldı, yerelde yeniden üretilemedi.
**Nasıl yakalandı:** Kırmızı koşunun iletisindeki ekran adları adım dosyasında arandı.
**Düzeltme:** ivme-oneri-kaizen#129: 23 adım öğeyi en çok 10 sn bekleyip tıklıyor; öğe hiç gelmezse test yine kırmızı olur.
**Kural:** Ekran testinde öğe beklenmeden `querySelector(...).click()` yazılmaz; `{"tikla": "..."}` adımı ya da bekleyen döngü kullanılır.
**Koruma:** ivme-oneri-kaizen › `tests/ekran/ekran.json` bekleyen adımlar. ortak: yok: kural `sablonlar/ekran-testleri/README.md` içinde; beklemeden sonra gelen sağlam tıklama metinden ayırt edilemediği için tarama kuralı yanlış alarm verir
**Türdeş:** Aday Atölyesi, Measure Sieve, Sentetik Veri ve WDL ekran.json dosyalarında aynı kalıp var; dosyalar değiştirilmedi.
**Anahtar:** querySelector null click, oynak test, menü bekleme, maymun, hoyrat, ekran.json, ivme
