<!-- bolum: Ürün ve iş mantığı -->
### Tarayıcı motoru alan sayısı tutmayan CSV satırlarında sütunları sessizce kaydırdı
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/data.js` (`parseDelimited`, `shapeTable`)
**Ne oldu:** Northwind `orders.csv` (830 satırın 176'sında adreste tırnaksız virgül) 830 satır 15 sütun okundu, "Sütun 15" eklendi, ülke sütununda 21 yerine 40 farklı değer çıktı; notlarda yalnız "Çok boşluk: Sütun 15 (%79)" yazdı, kaymanın nedeni söylenmedi.
**Kök neden:** `parseDelimited` ortak paketten gelen farklı uzunluktaki satırları olduğu gibi veriyor, `shapeTable` en geniş satıra göre dolduruyordu; alan sayısı başlıkla hiç karşılaştırılmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): Northwind CSV'siyle; ülke, ham satırın son alanı olarak csv modülüyle bağımsız sayıldı (21).
**Düzeltme:** otopano #35: fazla alanlı satır alınmıyor, eksik alanlı satırın sonu boş alınıyor, ikisi de satır sayısı ve ilk örnek satır numarasıyla notlara yazılıyor; kapanmayan tırnakta dosya okunmuyor. Kural ve metinler ShiftFlow #73 ile aynı.
**Kural:** K4: bozuk dosya sessizce okunmaz; alan sayısı başlıkla tutmayan satır kaydırılmaz, sayısı ve ilk satır numarasıyla bildirilir.
**Koruma:** otopano `html/test/ice_aktarma.js` (CI: `derleme.yml`, `node test/ice_aktarma.js`). ortak: yok: denetim her projenin okuma katmanında; şablondaki `tabloOku` (ysfdurak.com `sablonlar/ice-aktarma`) aynı doldurmayı hâlâ sessizce yapıyor.
**Türdeş:** Yapıştırılan metin aynı işlevden geçiyor, birlikte düzeldi. Excel dosyası okuma yolunda sorun yok. Eklenti CSV'yi Excel'in kendi açma işleviyle alıyor, bakılmadı. ShiftFlow'da aynı hata: ShiftFlow #73.
**Anahtar:** CSV, alan sayısı, sütun kayması, Sütun 15, tırnaksız virgül, kapanmamış tırnak, K4, Northwind
