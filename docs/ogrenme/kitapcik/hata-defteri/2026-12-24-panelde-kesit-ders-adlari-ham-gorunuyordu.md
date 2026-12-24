<!-- bolum: Ürün ve iş mantığı -->
### Panelde Kesit ders adları ham görünüyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=dusuk · bulan=kullanici · uygulanir=hepsi
**Nerede:** `sunucu/olcum/projeler.json` (beş Kesit kaydı)
**Ne oldu:** Panel "ders:python-nedir (kayıtta adı yok)" yazdı; İstatistik'te ders "ders:s55" olarak görünüyordu, hangi ders olduğu anlaşılmıyordu.
**Kök neden:** Ekran adları elle yazılıyordu; yüzlerce ders ve menü ekranı listeye hiç girmedi.
**Nasıl yakalandı:** Kullanıcının panel ekran görüntüsündeki "(kayıtta adı yok)" işareti.
**Düzeltme:** `araclar/portfoy/ders_adlari.py` adları uygulamaların kendisinden üretir (`sunucu/olcum/ders-adlari.json`), servis açılışta ekler.
**Kural:** Yüzlerce kayıtlık ad listesi elle tutulmaz, kaynağından üretilir ve eskidiği otomatik denetlenir.
**Koruma:** `sunucu/olcum/test/tutarli-panel.test.js` (her PR'da); `araclar/portfoy/ders_adlari.py --kontrol` haftalık güvenlik taramasında
**Türdeş:** Beş Kesit uygulamasının hepsi düzeltildi; menü ekranları tarayıcıda tek tek açılıp adı olmayan kalmadığı görüldü.
**Anahtar:** kayıtta adı yok, ekran adı, ders adı, projeler.json, ders-adlari.json
