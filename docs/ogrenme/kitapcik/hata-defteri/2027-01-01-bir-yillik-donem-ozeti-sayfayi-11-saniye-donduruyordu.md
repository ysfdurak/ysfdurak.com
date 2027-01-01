<!-- bolum: Sunucu, yük ve yayın -->
### Bir yıllık Dönem özeti sayfayı 11 saniye donduruyordu
**Etiket:** proje=destek-merkezi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** lib/domain.mjs `issues`
**Ne oldu:** 12.000 destekte 11,5 sn; süre kaydın karesiyle büyüdü.
**Kök neden:** Her kişi-gün için bütün destekler yeniden süzülüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** destek-merkezi#97: kişi+gün dizini; 0,8 sn.
**Kural:** Satır başına bütün listeyi süzen hesap dizinle yapılır; test süreyi değil okuma sayısının büyümesini ölçer.
**Koruma:** `destek-merkezi/tests/kalan-ocak.test.mjs`
**Türdeş:** Satır başına bütün listeyi süzen ya da arayan kod arandı. `git grep -E "\.map\(.*=> .*\.(filter|find)\(.*===.*\.(id|kod)"`: ysfdurak.com@49b5b15511: 1 dosya eşleşti (derleme sırasında birkaç form kümesi) · aday_atolyesi@46b9f9460d: 2 dosya eşleşti (sabit soru kategorileri ve en çok 200 olay) · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 1 dosya eşleşti (kontrol listesi türleri, onlarca satır) · zimmet@6404e5b0d4: 2 dosya eşleşti (ekipman türleri (sabit, kısa liste) ve açılışta kurulan örnek kişi) · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 1 dosya eşleşti (birim başına kişi listesi, onlarca satır) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** karesel, dizin, rapor, donma
