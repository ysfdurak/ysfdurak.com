<!-- bolum: Ürün ve iş mantığı -->
### Excel taklidinde iki fark: boş ölçüt 0 sayılmadı, YILORAN tanımsız kaldı
**Etiket:** proje=kesit-excel · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-excel `docs/motor/islevler.js`
**Ne oldu:** Ölçüt boş hücreye bağlıyken ÇOKETOPLA 600 yerine 100 verdi. YILORAN ad olarak tanınıyor ama #AD? dönüyordu, kullanıcı yazım yanlışı sandı.
**Kök neden:** Boş ölçüt boş metin sayılıyordu; Excel 0 sayar. İşlevin adı sözlükte vardı, tanımı yoktu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-excel#56: boş ölçüt 0 sayılır; YILORAN beş gün temeliyle eklendi.
**Kural:** Her işlev boş hücreye başvuran bağımsız değişkenle de belgedeki davranışa karşı sınanır. Ad sözlüğündeki her işlevin tanımı olur ya da sözlükten çıkar.
**Koruma:** `kesit-excel/tests/ileri-hoyrat.test.mjs`
**Türdeş:** yok: Excel işlevlerini taklit eden tek eğitim motoru Kesit Excel; ShiftFlow ve Otopano'nun formül farkları kendi kayıtlarında
**Anahtar:** ÇOKETOPLA, boş ölçüt, YILORAN, #AD?, işlev sözlüğü
