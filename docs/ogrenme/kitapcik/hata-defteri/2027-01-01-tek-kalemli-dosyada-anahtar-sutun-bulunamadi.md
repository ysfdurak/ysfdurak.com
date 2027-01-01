<!-- bolum: Ürün ve iş mantığı -->
### Tek kalemli dosyada anahtar sütun bulunamadı
**Etiket:** proje=kiyas · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Kıyas · web/js/core.js guessKey
**Ne oldu:** Aylar görünümü çalışmadı.
**Kök neden:** Tekillik ölçüsü tek satırda sonuç vermiyor.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kiyas#64: tek satırda yalnız adı kimlik olan ve değeri tutan sütun anahtar olur; yoksa söylenir.
**Kural:** İstatistikle tanıma yapan her yer 0 ve 1 satırla denenir.
**Koruma:** `kiyas/tests/tek-kalem.test.mjs`
**Türdeş:** yok: anahtar sütunu değerlerin tekilliğinden tahmin eden tek proje Kıyas
**Anahtar:** tek satır, anahtar sütun
