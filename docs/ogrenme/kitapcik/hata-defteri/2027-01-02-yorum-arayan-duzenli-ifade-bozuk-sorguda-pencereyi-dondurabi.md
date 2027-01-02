<!-- bolum: Güvenlik ve gizlilik -->
### Yorum arayan düzenli ifade bozuk sorguda pencereyi dondurabiliyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `web/js/acik-sil.js` (`removeColumnsStep`)
**Ne oldu:** Yayından önce yakalandı (1.13.0). Başında kapanmayan yorum işaretleri olan bir Power Query sorgusunda çalışma süresi her tekrarda ikiye katlanıyordu: 24 tekrarda 0,7 saniye, 40 tekrarda saatler.
**Kök neden:** Blok yorumu `[\s\S]*?` ile aranıyordu ve grubun tamamı tekrarlanıyordu. Aynı metin bir ya da birkaç yorum olarak bölünebildiği için motor bütün bölünmeleri denedi.
**Nasıl yakalandı:** CodeQL, PR denetiminde ("Inefficient regular expression").
**Düzeltme:** Yorum gövdesi kapanışı içeremeyecek biçimde yazıldı: `(?:[^*]|\*(?!\/))*`. Aynı metnin tek bölünüşü kaldı.
**Kural:** Tekrarlanan grubun içinde "her karakter" ifadesi kullanılmaz; gövde, bitiş işaretini dışarıda bırakacak biçimde yazılır.
**Koruma:** measure-sieve `tests/acik-sil.test.mjs`: 5.000 tekrarlı bozuk yorum 1 saniyenin altında bitmeli. CodeQL her PR'da koşar ve birleştirmeyi durdurur.
**Türdeş:** CodeQL açık depoların hepsinde her PR'da aynı kuralla çalışır.
**Anahtar:** ReDoS, backtracking, düzenli ifade, CodeQL, Power Query
