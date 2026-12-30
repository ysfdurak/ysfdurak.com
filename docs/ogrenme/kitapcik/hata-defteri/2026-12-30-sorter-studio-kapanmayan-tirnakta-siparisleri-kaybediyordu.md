<!-- bolum: Ürün ve iş mantığı -->
### Sorter Studio kapanmayan tırnakta siparişleri sessizce kaybediyordu (tekrar)
**Etiket:** proje=sorter-studio · tarih=2026-12-30 · ciddiyet=kritik · bulan=claude · uygulanir=hepsi
**Nerede:** sorter-studio 7.0.0 · `src/arayuz.js` (`kitapOku`), `src/ortak/ice-aktarma.js` (1.1.0)
**Ne oldu:** 41. satırında kapanmayan tırnak olan 100 siparişlik CSV'de 41 satır okundu; kalan 59 sipariş 41. satırın hücresine girdi. Ekran "1 hatalı satır" diyordu, 60 sipariş eksikti ve sorter kapasitesi eksik hacimle hesaplanacaktı. Ayrıca okunamayan dosyadan sonra önceki dosyanın "Bu veriyi kullan" düğmesi açık kalıyordu.
**Kök neden:** Ortak paket yalnız kodlama için kullanılıyor, metin SheetJS'e veriliyordu. Paketin 27 Aralık'taki düzeltmesi bu depoya ulaşmadı: yayma listesi 15 depoyu elle sayıyordu, gizli depolar da haftalık taramada yoktu. 27 Aralık kaydının Türdeş alanında Sorter Studio hiç geçmiyor.
**Nasıl yakalandı:** Dış bir portföy raporunun iddiası çalıştırılarak denendi. Raporun önerdiği düzeltme (`csvAyristir` içinde hata) işe yaramazdı: uygulama o işlevi çağırmıyordu.
**Düzeltme:** sorter-studio #4: paket 2.4.0, dört dosya kutusunda CSV `satirlariOku` ve `alanSayisiDenetle` ile okunur; uyarılar ekranda yazar; okunamayan dosyada eşleştirme ekranı temizlenir.
**Kural:** Ortak paketin depoda bulunması kullanıldığı anlamına gelmez: CSV metni başka bir okuyucuya verilmez. Düzeltmenin yayılacağı depolar elle sayılmaz, taramayla bulunur.
**Koruma:** Ortak: `araclar/guvenlik/tara.py` `csv-ortak-paket` kuralı (`araclar/guvenlik/test_tara.py`). sorter-studio `test/csv.test.js` ve `test/ekran.py`.
**Türdeş:** 35 depoda (gizli unite-atolyesi ve sql-atolyesi dahil) kural koşuldu: SheetJS'e CSV metni veren ve eski içe aktarma kopyası taşıyan yalnız Sorter Studio.
**Anahtar:** CSV, kapanmayan tırnak, SheetJS, XLSX.read, sessiz kayıp, ortak paket, eski kopya, gizli depo, tekrar
