<!-- bolum: Ürün ve iş mantığı -->
### Ctrl+Z metin kodu sayı olarak geri getirdi; baştaki sıfır kaybolabiliyordu
**Etiket:** proje=otopano · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** otopano `excel/src/Otoformul.vba` (`Otoformul_GeriAl`), değerlere çevirme, aşağı doldurma ve eski Excel kopyası
**Ne oldu:** Eşleşme düzeltmesi geri alınınca 3.000 metin barkodun 3.000'i sayı kaldı. "00123" gibi kodda sıfırlar gider.
**Kök neden:** Geri alma `.Formula = eski` yazıyordu; sayı biçimli hücreye yazılan "123" metnini Excel sayıya çevirir. Eski tür ve biçim saklanıyor ama kullanılmıyordu.
**Nasıl yakalandı:** Gerçek Excel denemesinde geri alınan kitap kaydedildi, türler kaynak dosyayla hücre hücre karşılaştırıldı. 5.000 satırlık ilk denemede bütün hücreler metin biçimli olduğu için görünmemişti.
**Düzeltme:** otopano #35: önce biçim, sonra türüne göre değer yazılır; Durum sütunu "Geri alındı" olur.
**Kural:** Geri alma değerle birlikte türü ve biçimi de geri getirir; testi türü de karşılaştırır.
**Koruma:** otopano `excel/test/ar/eslesme.py` (Excel'in yazma davranışını taklit eder, eski yöntemi kırmızıya düşürür; CI: `derleme.yml`). Gerçek Excel'de 667 ve 49.859 hücrede fark 0.
**Türdeş:** Bütçe Sapma makrosunda geri alma yok; kod metni taşıyan `.Value = .Value` yazımı arandı, bulunmadı.
**Anahtar:** VBA, geri alma, Ctrl+Z, barkod, baştaki sıfır, .Formula, tür kaybı
