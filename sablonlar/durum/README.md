# Durum belgesi şablonu (denetim GH-038)

Her depoda tek tip durum belgesi: `DURUM.md` (yedi alan), `tools/durum-kontrol.mjs` (denetim), `.github/workflows/durum.yml` (CI).
Yeni projeye kurmak:

```bash
mkdir -p tools .github/workflows
cp ../ysfdurak.com/sablonlar/durum/durum-kontrol.mjs tools/
cp ../ysfdurak.com/sablonlar/durum/durum.yml .github/workflows/
cp ../ysfdurak.com/sablonlar/durum/DURUM.sablon.md DURUM.md   # sonra alanları doldur
node tools/durum-kontrol.mjs
```

Denetim neyi yakalar: boş alan, `package.json`/sürüm notlarıyla uyuşmayan sürüm, 180 günden eski doğrulama tarihi,
dokümanlarda kalmış "[doğrulanacak: henüz kurulmadı / gönderilmedi / açılmadı]" işaretleri.
Kopyalar aynı olmalı: şablon değişince `durum-kontrol.mjs` her depoya yeniden kopyalanır.
