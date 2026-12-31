<!-- bolum: Ürün ve iş mantığı -->
### Tutar sütunundaki tek yazı gerçek Excel'de özeti "Type mismatch (13)" ile durdurdu
**Etiket:** proje=otopano · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** otopano `excel/src/Otooz.vba` (`OzPrepCol`, `OzRoles`, `OzAskMain`)
**Ne oldu:** 40 satırlık Net sütununda tek "bilinmiyor" hücresi varken Otomatik tasarla hata verip duruyordu; hücre sayıya çevrilince çalıştı.
**Kök neden:** Sütun sayı sayılıyordu ama `OzPrepCol` tek yazıda değer dizisini hiç doldurmuyordu; ana sayı sorusu bu boş diziyi okuyordu. LibreOffice boş diziyi hatasız okuduğu için CI yeşildi. Test yükleyicisi de tek yazılı sütunun tamamını metin yazıyordu, yani durum hiç sınanmamıştı.
**Nasıl yakalandı:** Gerçek Excel denemesi (28 Aralık 2026), cevabı önceden hesaplanmış kitapla.
**Düzeltme:** otopano #35: sayı sütunundaki yazı boş geçilir, satırı nota yazılır; ana sayı yalnız okunabilen sütundan seçilir.
**Kural:** LibreOffice yeşili gerçek Excel yerine geçmez; test yükleyicisi veriyi Excel'de duracağı türle yazar (karışık sütun karışık kalır).
**Koruma:** otopano `html/test/oz/anlam_bozuk_hucre.csv` (web ve eklenti) ve `excel/test/ar/anlam.bas` içindeki "ana sayı okunabilir olmalı" denetimi (CI: `derleme.yml`); düzeltmesiz kodda kırmızı.
**Türdeş:** VBA kullanan öteki depo Bütçe Sapma: aynı gün gerçek Excel'de sentetik testi 198/198 geçti, metin yazılmış tutarlı kaynakla da çalıştı.
**Anahtar:** VBA, Empty dizi, Type mismatch 13, LibreOffice hoşgörüsü, karışık sütun
