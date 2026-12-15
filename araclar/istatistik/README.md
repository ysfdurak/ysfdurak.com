# GitHub istatistik arşivi

GitHub ziyaret ve klon sayılarını 14 gün, paket indirmelerinin günlük dökümünü 30 gün tutar. Bu araç her gece
hepsini gizli `ysfdurak/istatistik` deposuna yazar ve bizim ürettiğimiz trafiği ayırır.

## Neyi nasıl ayırır

| Sayaç | Bizim ürettiğimiz | Nasıl ayrılır |
|---|---|---|
| ghcr paket indirmesi | ghcr görünürlük denetimi (14 Aralık 2026'ya kadar manifest GET'i), elle çekilen imaj | Sayfadaki günlük döküm − o gün denetimin çalışma sayısı − `kendi-indirmeler.json` |
| Release dosyası indirmesi | Bizim indirdiğimiz dosyalar | Birikimli sayı − `kendi-indirmeler.json` |
| Depo klonu | Her Actions işi, her Workers Builds derlemesi | Günlük klon − o günkü iş sayısı − Workers derlemesi − elle kayıt |
| Ziyaret | Sahibin kendi gezintisi | Ayrılamaz; GitHub dışından gelen yönlendirme (glama.ai, reddit, google…) organik işarettir |

Kalan gürültü: Dependabot, Glama gibi dizinlerin ve Claude oturumlarının klonları. Klon organiği bu yüzden üst sınırdır.

## Kurulum (bir kez)

1. Gizli depo: https://github.com/new → ad `istatistik`, **Private**, "Add a README" işaretli → Create.
2. Jeton: https://github.com/settings/personal-access-tokens/new
   - Ad `istatistik-arsivi`, süre 1 yıl, Resource owner `ysfdurak`
   - Repository access: **All repositories**
   - Permissions → Repository: **Administration: Read-only**, **Actions: Read-only** (Metadata kendiliğinden gelir)
3. Jetonu depoya koy: https://github.com/ysfdurak/istatistik/settings/secrets/actions/new → ad `TRAFIK_TOKEN`.
4. `sablonlar/istatistik/arsiv.yml` dosyası o depoda `.github/workflows/arsiv.yml` olur; Actions → İstatistik
   arşivi → Run workflow ile ilk çalışma.

Jeton yazma izni taşımaz: arşivi depo kendi `GITHUB_TOKEN`'ıyla yazar.

## Kendi indirmeni yazmak

Bir Release dosyasını, imajı ya da depoyu kendin indirdiysen `kendi-indirmeler.json` → `kayitlar`'a bir satır ekle:

```json
{"tarih": "2026-12-20", "tur": "paket", "hedef": "pusula-is-takip", "adet": 1, "neden": "Windows'ta kurum provası"}
```

`tur`: `paket` (hedef: paket adı), `release` (hedef: `<depo>/<etiket>/<dosya>`), `klon` (hedef: depo adı).

## Deneme

```bash
python3 -m unittest araclar/istatistik/test_arsiv.py
```
