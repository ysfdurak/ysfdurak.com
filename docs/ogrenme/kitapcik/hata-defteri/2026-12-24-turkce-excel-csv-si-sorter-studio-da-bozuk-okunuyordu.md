<!-- bolum: Ürün ve iş mantığı -->
### Türkçe Excel CSV'si Sorter Studio'da bozuk okunuyordu
**Etiket:** proje=sorter-studio · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorter-studio · `src/arayuz.js` (dört dosya kutusu) (24 Aralık 2026)
**Ne oldu:** Windows-1254 dosyada "Ürün Kodu", "Mağaza" bozuluyor, hiçbir sütun kendiliğinden eşleşmiyordu.
**Kök neden:** Dosya her yerde yalnız UTF-8 sayılıyordu. Portföyün ortak içe aktarma paketi (Aralık 2026) bu depoya alınmamıştı.
**Nasıl yakalandı:** 24 Aralık 2026 portföy denetimi: gerçek Windows-1254 dosyası yüklenerek.
**Düzeltme:** `src/ortak/ice-aktarma.js` eklendi; sipariş, ürün, ölçüm ve geçmiş veri kutuları tek `kitapOku` işlevinden okuyor.
**Kural:** Dosya okuyan her projede baytları metne ortak paket çevirir; `new TextDecoder('utf-8')` doğrudan kullanılmaz.
**Koruma:** sorter-studio `test/ekran.py` ("Türkçe Excel CSV…" üç denetim); eski kodda kırmızı
**Türdeş:** sorter-studio içindeki dört dosya kutusunun dördü. warehouse-decision-lab aynı paketi zaten kullanıyor.
**Anahtar:** CSV, Windows-1254, bozuk harf, Excel, kodlama, �
