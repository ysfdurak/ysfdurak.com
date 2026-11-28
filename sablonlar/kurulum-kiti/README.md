# Kurulum kiti şablonu

Bir portföy projesini **kuruma hazır** hâle getirmek için başlangıç dosyaları. Kurallar ve nedenleri: [docs/KURUMA_HAZIR.md](../../docs/KURUMA_HAZIR.md). İlk ve en eksiksiz örnek: **İvme** (`ysfdurak/ivme-oneri-kaizen`). Kod parçası (bildirim kartı, API ucu, testler) için oraya bakın.

| Dosya | Nereye | Ne değişir |
|---|---|---|
| `CHANGELOG.md` | depo kökü | tarih ve ilk sürümün içeriği |
| `surum.yml` | `.github/workflows/` | `<PROJE>`, `<proje>`, sürüm sabiti dosyası (`lib/surum.ts`), paketleme komutu |
| `workers/Dockerfile` | `kurulum/` | yalnız Cloudflare Workers projeleri. Derleme ortamı adı (`CLOUDFLARE_ENV=kurum`) |
| `workers/baslat.sh` | `kurulum/` | izin verilen ayar adları listesi, ilk şifre değişkeninin adı |
| `workers/duman-testi.sh` | `kurulum/` | giriş ucu ve beklenen yanıtlar |
| `workers/yedek.mjs` | `kurulum/` | çalışma alanı tablosu ve özet sorgusu (`workspace`, `users`) |

VPS projelerinde (Node + PostgreSQL) Dockerfile zaten vardır. Kurum için ayrı bir `kurulum/compose.yml` (uygulama + PostgreSQL + birim) ve `pg_dump` yedeği yazılır.

## Uygulama sırası (her projede)

1. Kurum kipi: demo ve ölçüm kapalı, boş başlangıç, ilk yönetici şifresi ortam değişkeninden. Testini yaz.
2. Sürüm sabiti + `CHANGELOG.md` + sürüm tutarlılığı testi.
3. Haberleşme: `/api/kurulum` (yalnız yönetici, yalnız kurum kipi), Tanımlar'da kart, `<PROJE>_BILDIRIM_URL` ve `<PROJE>_SURUM_URL`. Ölçüm servisinde `projeler.json` ve `surumler.json` kaydı.
4. `kurulum/` klasörü: Dockerfile, compose, `.env.ornek`, Caddy örneği, yedek, duman testi, `KURULUM.md`.
5. CI'a `docker` işi (duman testi), `surum.yml`.
6. README "Kurumda kurulum" bölümü, site `projects.ts` → `kurulum`.
7. `tara.py --audit` temiz, PR. Birleşince `vX.Y.Z` etiketi. İlk Release'ten sonra ghcr.io paketini herkese açık yap.
