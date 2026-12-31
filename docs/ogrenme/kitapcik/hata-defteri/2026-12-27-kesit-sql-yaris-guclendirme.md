<!-- bolum: Ürün ve iş mantığı -->
### Yarışta iki sürümün de yanlış yaptığı sorgular kök nedene göre kapatıldı
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js`
**Ne oldu:** Oracle `TO_DATE('05.03.2024 08:00', 'DD.MM.YYYY HH24:MI')` boş, `'Maaş: ' || salary` 145000.0 (doğrusu 145000.00), `1 / 0` boş, ON'suz JOIN çapraz birleşim verdi; hiçbirinde ileti yoktu. TO_CHAR 42.284 satırda 650 ms'den 1.122 ms'ye çıkmıştı.
**Kök neden:** Biçim metni yok sayılıyordu, sütunun ondalık basamağı bilinmiyordu, SQLite'ın hoşgörüsü (sıfıra bölme NULL, ON'suz JOIN geçerli) öğrenciye aynen yansıyordu. Biçim her satırda yeniden çözülüyor, kullanılmayan bütün parçalar da hesaplanıyordu.
**Nasıl yakalandı:** Yarış hakemi; beklenen değerler gerçek PostgreSQL 16.16 ve belgelenmiş kuraldan.
**Düzeltme:** kesit-sql #105: aralıklar çalışırken hesaplanır, biçim çözülür, ölçek sütun türünden okunur, sunucunun reddettiği yapı nedenini söyleyen iletiyle reddedilir. Biçim sorgu başına bir kez derlenir.
**Kural:** Hoşgörülü bir motorla başka bir sunucu taklit edilirken sunucunun REDDETTİĞİ girdiler de sınanır; yeni eklenen her ret, geçerli yakın yazımlarla (LAG içinde bölme, EXTRACT(… FROM (…))) ayrıca denenir.
**Koruma:** kesit-sql `tests/gerileme-kumesi.cjs` (`progress-quality.yml`), "guclendirme" kümeleri; Oracle değerleri `oracle-denetim.yml` ile gerçek Oracle'da
**Türdeş:** Sıfıra bölme üç kipte, ON'suz JOIN dört kipte, takma adsız alt sorgu iki kipte eklendi.
**Anahtar:** interval, to_date, ölçek, sıfıra bölme, join, to_char, hız
