<!-- bolum: Ürün ve iş mantığı -->
### Alan sayısı başlıkla tutmayan CSV satırları sütunları sessizce kaydırdı
**Etiket:** proje=ShiftFlow · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow, `shiftflow/engine/io.py` (`parse_text_table`, `frame_from_rows`)
**Ne oldu:** Northwind `orders.csv` dosyasında 830 satırın 176'sında adresin içinde tırnaksız virgül vardı (15 alan, başlıkta 14). Dosya 830 x 15 okundu, sona "Sütun 15" eklendi, hiçbir uyarı çıkmadı; ülke sütununda 21 yerine 40 farklı değer göründü, ülkeye göre kırılım yanlış çıktı.
**Kök neden:** Ortak içe aktarma paketi satırları olduğu gibi (farklı uzunlukta) veriyor; `frame_from_rows` tabloyu en geniş satıra göre dolduruyor (`width = max(len(r))`) ve alan sayısını başlıkla karşılaştırmıyordu. Kapanmayan tırnak da dosyanın kalanını tek hücreye topluyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): Northwind CSV'leriyle (neo4j-contrib/northwind-neo4j); ülke, ham satırın son alanı olarak csv modülü ve pandas ile bağımsız hesaplandı (pandas aynı dosyada hata verip duruyor).
**Düzeltme:** ShiftFlow #73: fazla alanlı satır alınmıyor, eksik alanlı satırın sonu boş alınıyor; ikisi de satır sayısı ve ilk örnek satır numarasıyla uyarılıyor ("176 satırın alan sayısı başlıkla tutmuyor; ilk örnek: satır 4 … okunan 654, atlanan 176"); kapanmayan tırnak satır numarasıyla hata veriyor.
**Kural:** K4: bozuk dosya sessizce okunmaz; alan sayısı başlıkla tutmayan satır kaydırılmaz, sayısı ve ilk satır numarasıyla bildirilir, okunan + atlanan = dosyadaki veri satırı.
**Koruma:** ShiftFlow `tests/test_zor_veri_27_ara.py` (CI: `windows.yml`, `python -m pytest`). ortak: yok: denetim her projenin kendi okuma katmanında; şablondaki `tablo_oku` (ysfdurak.com `sablonlar/ice-aktarma`) aynı doldurmayı hâlâ sessizce yapıyor, orada ayrıca ele alınmalı.
**Türdeş:** Excel okuma yolunda sorun yok (ızgara dikdörtgen). Yapıştırılan metin aynı işlevden geçtiği için birlikte düzeldi. Otopano'da aynı hata: otopano #35 (excel-araclari-02).
**Anahtar:** CSV, alan sayısı, sütun kayması, tırnaksız virgül, Sütun 15, kapanmamış tırnak, K4, Northwind
