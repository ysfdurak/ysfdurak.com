# Kıyas gerçek dosya denemesinin betikleri (22 Aralık 2026)

Yeniden denemek için saklanır; CI'da çalışmaz. Yollar o günkü çalışma alanını (`/home/claude/...`) gösterir, çalıştırmadan önce düzeltilir. Sonuçlar: `../kiyas.md` ve kiyas deposunda `docs/GERCEK_DOSYA_TESTLERI.md`.

- `karma.py`: gerçek kitaplardan, cevabı bilinen ağır değişiklikli sürümler üretir. `agir.mjs`, `hd.mjs`, `poz.mjs`: Kıyas'ın cevabını bununla karşılaştırır.
- `sicb.mjs`: gerçek kalemlere sıçrama yerleştirip kaçının bulunduğunu sayar. `sic.mjs`, `emtia.py`: aylık emtia fiyatlarıyla deneme.

Deneme dosyaları depoya konmaz: Enron kitaplarında kişisel veri vardır.
