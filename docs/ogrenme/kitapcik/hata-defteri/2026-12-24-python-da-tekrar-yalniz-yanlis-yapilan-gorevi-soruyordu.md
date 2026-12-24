<!-- bolum: Ürün ve iş mantığı -->
### Python'da tekrar yalnız yanlış yapılan görevi soruyordu
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python `kaynak/app.js`, `noteWrong`, `noteRight`, `dueReviews` (24 Aralık 2026)
**Ne oldu:** İlk seferde doğru çözülen görev bir daha hiç gelmiyordu. Yanlış yapılan da üç doğrudan sonra siliniyordu. SQL ve Power BI'da çözülen her görev geliyordu.
**Kök neden:** Tekrar, 'yanlışlar listesi' olarak yazılmış. Unutma, yanlış yapmakla aynı şey sanılmış.
**Nasıl yakalandı:** Beş uygulamanın tekrar kuralları yan yana konunca.
**Düzeltme:** Ortak kural (`kesit-tekrar.js`): çözülen her ders ve pratik görevi 1, 3, 7, 16, 35 günde gelir, yanlış yapılan başa döner. Eski yanlış listesi gelecek günü ve yanlış sayısı korunarak çevrilir. Daha önce çözülmüş görevler günde 10'ar dağıtılır. Tekrarda çözülmüş kod görevi boş açılır, eski çözüm ekranda durmaz.
**Kural:** Tekrar öğrenilen her şeyi kapsar, yalnız yanlışı değil. Eski kayıt biçimi yeni kurala geçerken gün ve sayı korunur, yığılma dağıtılır.
**Koruma:** kesit-python `tests/kayit_test.py` (eski kayıt ve 3. adım: ilk kez çözülen görev yarına girer)
**Türdeş:** kesit-sql ve kesit-powerbi zaten bu kuraldaydı, eski hesapla 400 gün karşılaştırıldı, aynı. kesit-excel ve kesit-istatistik'te tekrar hiç yoktu (KEX-05, KIS-03).
**Anahtar:** aralıklı tekrar, spaced repetition, kayıt göçü, yanlış listesi
