<!-- bolum: Ürün ve iş mantığı -->
### Excel kendi verdiği büyük yedeği geri almıyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel `docs/js/sayfalar.js`, yedek yükleme sınırı (24 Aralık 2026)
**Ne oldu:** Yedek dosyası 200 KB'tan büyükse reddediliyordu; uzun taslakları olan kişinin yedeği bu sınırı aşabilir.
**Kök neden:** Sınır, küçük bir örnek yedeğe bakılarak konmuştu; uygulamanın yazabileceği en büyük yedekle karşılaştırılmamıştı.
**Nasıl yakalandı:** Dolu kayıt testi için yayındaki sürümle gerçek yedek üretilince.
**Düzeltme:** Sınır 5 MB: tarayıcı deposunun tamamından büyük yedek olamaz.
**Kural:** Yükleme sınırı, aynı uygulamanın üretebileceği en büyük dosyadan küçük olamaz.
**Koruma:** kesit-excel `tests/tarayici_on_test.py` (300 KB yedek geri yüklenir; eski sınırla kırmızı görüldü)
**Türdeş:** Öteki dört Kesit'in yedek yüklemesinde dosya boyu sınırı yok (kod okundu).
**Anahtar:** yedek, dosya sınırı, geri yükleme
