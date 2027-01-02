<!-- bolum: Ürün ve iş mantığı -->
### RETURN [Ölçü] yazımında RETURN tablo adı sanıldı
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `web/js/health.js` (`atoms`)
**Ne oldu:** `VAR x = 1 RETURN [Ciro] * x` formülünde RETURN ile ölçü arasında boşluk olduğu için "RETURN tablosunun Ciro sütunu" okunuyordu. RETURN'e bakan sağlık kuralları bu yazımda yanılıyordu.
**Kök neden:** DAX'ta tablo adı ile köşeli ayraç arasında boşluk olabilir; okuyucu ayraçtan önceki her sözcüğü tablo adı sayıyordu, dilin kendi sözcüklerini ayırmıyordu.
**Nasıl yakalandı:** Öteki araçların örnekleriyle yapılan yarıştan sonra, yeni kuralların gerçek modellerdeki bulguları tek tek okunurken "RETURN [On Hand Units]" yazısı görüldü.
**Düzeltme:** RETURN, IN, NOT, AND, OR tablo adı sayılmaz; kullanılmayan değişken bulgusu 856'dan 689'a indi.
**Kural:** Ayrıştırıcının "ad" saydığı yerde dilin ayrılmış sözcükleri ayrıca sınanır. Bulgu metni gözle okunur; sayı tek başına yanlışı göstermez.
**Koruma:** `tests/is-hatasi.test.mjs` → "Değişken kapsamı: … RETURN [Ölçü] tablo sanılmaz".
**Türdeş:** Başka projede DAX'ı sözcüklerine ayıran kod yok; Sorgu Haritası Power BI dosyasını Measure Sieve'in ortak okuyucusuyla okur, sağlık kurallarını çalıştırmaz.
**Anahtar:** RETURN, tablo adı, ayrılmış sözcük, tokenizer, DAX, Measure Sieve
