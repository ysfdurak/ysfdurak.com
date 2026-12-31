<!-- bolum: Arayüz -->
### Çeviri aracı noktayla biten kısa Türkçe metni atlıyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** `tools/i18n/segments.mjs`
**Ne oldu:** "Yedek kaydedilmedi." sözlüğe düşmedi ve derleme "çevrilmemiş metin 0" dedi. Aynı nedenle İngilizce Fine-Kinney notunda "dk." kalmıştı.
**Kök neden:** İçinde nokta olan, Türkçeye özgü harf taşımayan iki sözcüklük metin CSS seçicisi sanılıyordu.
**Nasıl yakalandı:** Yeni eklenen ileti sözlükte aranınca bulunamadı.
**Düzeltme:** durus-ergonomi#91: noktayla biten metin seçici sayılmaz; "dk." → "min.".
**Kural:** Yeni ileti eklenince sözlükte olduğu tek tek görülür; "çevrilmemiş 0" sayısı yalnız aracın tanıdığı metni sayar.
**Koruma:** `durus-ergonomi/.github/workflows/kontroller.yml`: Derlenmiş sayfalar kaynakla aynı mı (düzelen araçla sözlük ve İngilizce sayfa yeniden üretilir, fark ya da boş çeviri kırmızı)
**Türdeş:** Bu araç yalnız Duruş'ta; öteki projeler ortak `araclar/i18n` kullanıyor.
**Anahtar:** çeviri, segments, seçici, dk., çevrilmemiş metin
