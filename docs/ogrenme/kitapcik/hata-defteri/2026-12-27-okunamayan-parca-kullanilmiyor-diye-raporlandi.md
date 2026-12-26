<!-- bolum: Ürün ve iş mantığı -->
### Okunamayan parça kullanılmıyor diye raporlandı
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=ajan · uygulanir=hepsi
**Nerede:** Ölçü Eleği (TMDL okuma), Sorgu Haritası (lehçe komutları), ShiftFlow (formül sütunu), Termin Olasılığı (MS Project listesi)
**Ne oldu:** Dört projede on üç bulgu. Ölçü Eleği'nde defaultDetailRowsDefinition ve dataCoverageDefinition ifadeleri, relationships.tmdl dışında tanımlanan ilişki ve "nesne başına dosya" düzeni okunmadı: yalnız orada geçen sütun ve ölçüler "kullanılmıyor" çıktı; araç bunları silmeyi öneriyor. Sorgu Haritası'nda Snowflake INSERT ALL, Spark INSERT INTO … TABLE, PostgreSQL TABLE, IDENTIFIER() ve BigQuery CLONE komutlarında kaynak ya da hedef tablo bildirimsiz düştü. ShiftFlow önbellek değeri olmayan formül sütununu uyarısız boş okudu. Termin Olasılığı özet satırının kendi öncülünü sessizce düşürdü.
**Kök neden:** Okuyucu tanıdığı düzenleri işledi, tanımadığını atladı; atlanan parça sonuçta "yok" ile aynı göründü. "Okuyamadım" ile "yok" ayrı durum olarak tutulmadı.
**Nasıl yakalandı:** 27 Aralık 2026 zor veri turu: her bulguyu bir test ajanı buldu, ayrı bir denetim ajanı taze klonda yeniden üretti (74 doğrulanmış bulgu). Ölçü Eleği gerçek araç çıktısıyla (Tabular Editor 3.28 düzeni), Sorgu Haritası sqlglot karşılaştırmasıyla denendi.
**Düzeltme:** proje düzeltmeleri ayrı PR'larda, 27 Aralık 2026 zor veri turu.
**Kural:** Okunamayan ya da tanınmayan girdi parçası "kullanılmıyor", "boş", "bağlı değil" sonucuna dönüşmez: sonuç "bilinmiyor" olur ve neyin okunamadığı ekranda yazar. Silme ya da temizleme öneren araç, okunamayan parça varken o öneriyi yapmaz. Tam metin: `docs/KONTROL_LISTESI.md` → "Kural: zor veri" K5.
**Koruma:** ortak: yok: girdi türü (TMDL, SQL lehçesi, Excel, MS Project) projeye özgüdür; ortak girdi takımı da yazılamaz. Her projede "tanınmayan parça varken sonuç bilinmiyor" testi, proje düzeltme PR'larıyla gelir.
**Türdeş:** Dış dosya düzeni okuyan öteki projeler: Sırdaş (Office dosyaları), Otopano (Excel), Kesit Power BI. Bu gözle henüz bakılmadı; proje PR'larında bakılacak.
**Anahtar:** okunmadı, kullanılmıyor, bilinmiyor, TMDL, INSERT ALL, lehçe, formül önbelleği, özet satırı, sessiz düşme, silme önerisi
