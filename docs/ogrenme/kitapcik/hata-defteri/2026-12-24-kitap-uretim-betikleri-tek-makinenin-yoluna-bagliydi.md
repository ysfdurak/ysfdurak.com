<!-- bolum: Ürün ve iş mantığı -->
### Kitap üretim betikleri tek makinenin yoluna bağlıydı
**Etiket:** proje=unite-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** unite-atolyesi · `kaynak-kod/olustur.py`, `icerik/*.py`, `testler/` (24 Aralık 2026)
**Ne oldu:** Başka oturumda kitap yeniden üretilemiyor, yayındaki kitabın kaynağından ayrılıp ayrılmadığı görülmüyordu.
**Kök neden:** Yollar /home/claude/… olarak yazılmıştı; üretimi CI'da deneyen adım yoktu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi (belgede bilinen sınır olarak yazılıydı).
**Düzeltme:** Yollar depo köküne göre. Telifli ham sayfa metni UNITE_KAYNAK ile verilir, git'e girmez.
**Kural:** Üretilen dosyası depoda duran her projede CI o dosyayı boş klasörde yeniden üretip karşılaştırır.
**Koruma:** unite-atolyesi `testler/uretim_test.py` (beş kitap bayt bayt aynı, eski kodda kırmızı)
**Türdeş:** unite-atolyesi'nde icerik, kaynak-kod, testler, tools klasörlerinin hepsi taranıyor.
**Anahtar:** mutlak yol, /home/claude, yeniden üretim, kitap
