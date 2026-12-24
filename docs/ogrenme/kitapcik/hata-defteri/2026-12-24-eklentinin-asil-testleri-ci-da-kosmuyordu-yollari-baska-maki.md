<!-- bolum: Ürün ve iş mantığı -->
### Eklentinin asıl testleri CI'da koşmuyordu, yolları başka makineye bağlıydı
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `excel/test/ar/*.py`, `excel/test/*.py`, `html/test/recalc*.py`, `.github/workflows/derleme.yml` (24 Aralık 2026)
**Ne oldu:** 20'den çok betikte sabit `/home/claude/...` yolu vardı; başka biri çalıştıramıyordu. CI eklentinin özetini web'le karşılaştırmıyordu, iki sürüm sessizce ayrışabilirdi.
**Kök neden:** Betikler tek seferlik deneme olarak yazıldı, depoya öyle girdi. İki dilde yazılmış aynı kuralı birbirine bağlayan ortak beklenen değer yoktu.
**Nasıl yakalandı:** Denetimde betik başka klasörde çalıştırılınca.
**Düzeltme:** Yollar dosyanın kendi yerinden bulunur; LibreOffice kendi profili ve boş portla açılır. Ortak `esit_beklenen.json`: web ve eklenti aynı dosyaya karşı iki ayrı işte sınanır. Özet, formül paketi ve şerit CI'da.
**Kural:** Aynı kural iki dilde yazılıysa ikisini aynı beklenen dosya sınar. Depoya giren betikte sabit kullanıcı yolu olmaz.
**Koruma:** `html/test/esit_ozet.js`, `excel/test/ar/esit_ozet.py`; CI `eklenti_esit` işi
**Türdeş:** Depoda `/home/claude` araması artık boş. Öteki depolarda aranmadı.
**Anahtar:** sabit yol, LibreOffice, VBA, web–eklenti eşitliği, CI
