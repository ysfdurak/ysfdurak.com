<!-- bolum: Ürün ve iş mantığı -->
### Kendi dosyasıyla ilk rapora en az beş işlemle varılıyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow tarayıcı demosu, dosya yüklendikten sonraki boş akış ekranı (`web/app.js`, `web/sfweb.py`) (24 Aralık 2026)
**Ne oldu:** Örnek akış tek tıkla açılıyordu, kendi dosyasını yükleyen kişi ise boş adım listesiyle kalıyordu: menü aç, adım seç, form doldur, aktar.
**Kök neden:** Demo örnek veriyle tasarlandı; "kendi dosyam geldi, şimdi ne?" anı için ekran yoktu.
**Nasıl yakalandı:** Yalın göz: aynı iş dört kardeş araçta işlem sayısıyla ölçüldü.
**Düzeltme:** Sütunlara bakan tek öneri kutusu; "Kur ve Excel'e aktar" ile iki işlem (dosya seç, düğme). Ne yapılacağı kutuda yazar, tek geri al hepsini kaldırır, emin olunamazsa öneri çıkmaz. Dosya penceresi .xls de seçtirir.
**Kural:** İlk ekran örnekle değil kullanıcının kendi dosyasıyla da denenir ve işlem sayısı ölçülür. Kendiliğinden temizlik ancak yanlış olamayacağı durumda yapılır (tekrarlı satır yalnız kayıt numarası varsa atılır).
**Koruma:** `tests/test_web_oneri.py` (toplamlar dosyadan ayrıca hesaplanır; TR/EN ekran akışı)
**Türdeş:** Üç dosya penceresi de (karşılama, + Dosya, kaynak değiştir) .xls alır. Masaüstü sürümüne öneri eklenmedi.
**Anahtar:** ilk kullanım, boş ekran, işlem sayısı, öneri, tekrarlı satır, .xls
