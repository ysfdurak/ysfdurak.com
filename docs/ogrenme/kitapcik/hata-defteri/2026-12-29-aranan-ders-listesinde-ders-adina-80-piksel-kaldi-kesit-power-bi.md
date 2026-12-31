<!-- bolum: Arayüz -->
### Aranan ders listesinde ders adına telefonda 80 piksel kaldı (Kesit Power BI)
**Etiket:** proje=kesit-powerbi,kesit-python,kesit-sql · tarih=2026-12-29 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-powerbi · `app/app.css` (kaynak), `index.html` (yayın)
**Ne oldu:** Telefonda ders listesi aranınca ya da süzülünce rozetler (DAX, alıştırma, seviye) ders adının yanında kalıyor, ad 80 piksellik sütuna sıkışıyordu.
**Kök neden:** Rozetleri alta indiren kural, listenin durduğu yere göre yazılmıştı (ön koşul, bölüm, konu). Aranan liste bölüm başlığı olmadan geliyor, kural ona uymuyordu.
**Nasıl yakalandı:** Hoyrat testinin rastgele bölümü (uzun sözcük aranırken 5 piksel kesik).
**Düzeltme:** Kural ders listesinin bütün biçimlerini kapsar.
**Kural:** Aynı satır birkaç yerde çiziliyorsa telefon kuralı satıra yazılır, bulunduğu yere değil; arama ve süzgeç sonucu da açılıp bakılır.
**Koruma:** ortak: hoyrat testi, rastgele bölüm.
**Türdeş:** Kesit Python'da telefon kuralı hiç yoktu (ada 123 piksel), Kesit SQL'de yalnız 400 pikselin altında çalışıyordu (412'de 154 piksel). Üçü de 560 pikselin altında aynı düzene geçti. Excel ve İstatistik bu listeyi kullanmıyor.
**Anahtar:** telefon, ders listesi, rozet, arama sonucu
