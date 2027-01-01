<!-- bolum: Ürün ve iş mantığı -->
### Yalnız model taşıyan dosyada bütün ölçüler silinebilir göründü
**Etiket:** proje=measure-sieve · tarih=2027-01-01 · ciddiyet=kritik · bulan=hoyrat-test · uygulanir=mcp
**Nerede:** Ölçü Elek · web/js/core.js, mcp/server.mjs temiz_kopya_olustur
**Ne oldu:** Temiz kopya bütün ölçüleri sildi, "Doğrulama geçti" yazdı.
**Kök neden:** Boş rapor, kullanım kanıtı sayıldı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** measure-sieve#82: veri gösteren görseli olmayan rapor rapor sayılmaz; kopya aracı uyarır.
**Kural:** "Kullanılmıyor" demek için kullanımın aranabildiği bir yer olmalı; kanıtın yokluğu yokluğun kanıtı değildir.
**Koruma:** `measure-sieve/tests/ortak-model.test.mjs`
**Türdeş:** Raporu olup olmadığına göre "kullanılmıyor" diyen kod arandı. `git grep -E "hasReport|raporVar|noReport|reportCount"`: ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 8 dosya eşleşti (aynı motorun eşitlenmiş kopyası; boş rapor burada da rapor sayılmaz, kendi bağlantı okuyucusu "kullanılmıyor" demek için görsel ve tam model ister) · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti
**Anahtar:** ortak model, boş rapor, kullanılmayan ölçü, silme
