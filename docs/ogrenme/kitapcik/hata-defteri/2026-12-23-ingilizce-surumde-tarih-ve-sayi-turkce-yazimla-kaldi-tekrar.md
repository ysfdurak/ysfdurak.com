<!-- bolum: Ürün ve iş mantığı -->
### İngilizce sürümde tarih ve sayı Türkçe yazımla kaldı (tekrar)
**Etiket:** proje=ShiftFlow, otopano, destek-merkezi, pusula-is-takip, ariza-defteri, nabiz, zimmet, durus-ergonomi, ivme-oneri-kaizen · tarih=2026-12-22 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Dokuz projenin İngilizce ekranı ve Excel çıktısı (22 Aralık 2026)
**Ne oldu:** ShiftFlow'un İngilizce penceresi "1.250,5" ve "02.03.2026" gösteriyordu; panoya kopyalanan "1250,5" İngilizce Excel'de metin oluyordu. Öbürlerinde tarih "17.12", "01.01.2027" ya da "28/12/2026" yazıyordu; ABD'li okur gün ile ayı karıştırır.
**Kök neden:** Metinler çeviriden geçiyordu, ama biçimi elle dizen kod (`split('-').reverse()`, `dd.mm.yyyy`) çeviri denetiminin görmediği yerdeydi. Kural aralıkta Duruş'ta yazılmıştı; koruması yalnız Duruş'taydı.
**Nasıl yakalandı:** İngilizce sürümler gerçek dosyayla ve bütün ekranları gezen betikle denenince.
**Düzeltme:** İngilizcede tarih ay adıyla (2 Mar 2026), sayı nokta ondalıkla yazılır (ShiftFlow #55, otopano #10, destek-merkezi #72, pusula-is-takip #100, ariza-defteri #62, nabiz #87, zimmet #65, durus-ergonomi #83, ivme-oneri-kaizen #111).
**Kural:** Bir projede bulunan dil hatasının koruması bütün İngilizce sürümleri tarar; yalnız bulunduğu depoda kalmaz.
**Koruma:** `araclar/guvenlik/tara.py` → `en-gun-ay` (haftalık, bütün depolar; `araclar/guvenlik/test_tara.py` → `IngilizceGunAy`); `ShiftFlow/tests/test_ui_dil.py` → `test_numbers_and_dates_follow_the_window_language`; `destek-merkezi/tests/ingilizce-gercek.test.mjs`.
**Türdeş:** Kural bütün depolarda koşuldu; kalan bulgu yok. Python motorlarının veriye yazdığı metin tarih (ShiftFlow birleştirme adımı) bilerek dile göre değişmez.
**Anahtar:** İngilizce, tarih biçimi, gün ay sırası, ondalık, Excel, dd.mm.yyyy
