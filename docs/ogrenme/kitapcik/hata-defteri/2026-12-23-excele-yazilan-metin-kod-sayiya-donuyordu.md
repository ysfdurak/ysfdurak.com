<!-- bolum: Ürün ve iş mantığı -->
### Eklentinin geri açtığı metin kodlar Excel'de sayıya dönüyordu
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Sırdaş Excel eklentisi 1.3.8, "Bu çalışma kitabını geri aç" (23 Aralık 2026)
**Ne oldu:** Metin olan `573744` ve `0012` geri açılınca sayı oluyor, baştaki sıfır siliniyordu; dokunulmayan metin sütunları da etkileniyordu.
**Kök neden:** Office.js'te `range.formulas` ile metin yazmak elle yazmak gibidir. Testteki taklit Excel yazılanı olduğu gibi sakladığı için hata görünmüyordu.
**Nasıl yakalandı:** Büyük veri denemesinde kod okunurken; taklit gerçek Excel gibi çevirecek hâle getirilince 162.000'den fazla hücrede doğrulandı.
**Düzeltme:** Metnin başına görünmeyen kesme konur; "@" biçimli hücreye dokunulmaz (sirdas #60).
**Kural:** Taklit nesne, taklit ettiği programın değeri değiştirdiği yerleri de taklit eder.
**Koruma:** `sirdas/test/eklenti/iki_bolme_test.py` → "metin kodlar metin kalır", her PR'da.
**Türdeş:** yok: Office.js kullanan başka proje yok (Otopano ve Bütçe makroları VBA).
**Anahtar:** Office.js, formulas, metin, sayı, baştaki sıfır, taklit, Excel eklentisi
