# {AD}: kurumda kurulum (Docker)

{AD} kurumun kendi sunucusunda Docker ile çalışır; veri kurum ağında, `{VERI}` biriminde kalır. {ACIKLAMA}

> **Kısaca:** [Sürümler](https://github.com/ysfdurak/{DEPO}/releases) sayfasından `{DEPO_KUCUK}-<sürüm>-kurulum-kiti.zip`
> indirin → `.env.ornek`'i `.env` olarak kopyalayıp doldurun → `docker compose up -d` → önüne HTTPS veren ters vekil koyun.

## 1. Gerekenler

| Gereken | Not |
|---|---|
| Linux sunucu (ya da Windows Server + Docker) | {KAYNAK} |
| Docker Engine 24+ ve Compose | `docker compose version` |
| HTTPS veren ters vekil | Caddy, nginx ya da IIS (ARR). Uygulama yalnız `127.0.0.1:{PORT_DIS}` dinler. |
| İnternet | **Gerekmez.** İnternetsiz sunucuda imaj arşivi kullanılır (aşağıda). |

## 2. Paketi indirip doğrulayın

```bash
sha256sum -c SHA256SUMS.txt --ignore-missing
unzip {DEPO_KUCUK}-<sürüm>-kurulum-kiti.zip && cd {DEPO_KUCUK}-<sürüm>-kurulum-kiti
```

**İnternetsiz sunucu:** imajı arşivden yükleyin; compose aynı adı bulur ve dışarıdan çekmez.

```bash
gunzip -c {DEPO_KUCUK}-<sürüm>-docker-imaji.tar.gz | docker load
```

## 3. Ayarlar ve çalıştırma

```bash
cp .env.ornek .env
nano .env        # aşağıdaki tablodaki zorunlu alanlar
docker compose up -d
docker compose ps            # "healthy" görünmeli
curl -s http://127.0.0.1:{PORT_DIS}/healthz
```

| Ayar | Ne yazılır |
|---|---|
{AYARLAR}

{ILK_KULLANICI}

## 4. HTTPS (ters vekil)

```caddy
# Caddyfile örneği
{AD_KUCUK}.kurum.local {
    reverse_proxy 127.0.0.1:{PORT_DIS}
}
```

nginx'te `proxy_pass http://127.0.0.1:{PORT_DIS};` ile `proxy_set_header Host $host; proxy_set_header X-Forwarded-Proto https;`
satırları yeter. `APP_URL` bu adresle aynı olmalı (çerezler buna göre `Secure` olur).

## 5. BT için: veri nerede, dışarıya ne gider?

| Soru | Cevap |
|---|---|
| Veri nerede? | `{VERI}` Docker biriminde ({VERI_ACIKLAMA}). |
| Yedek | Birimi yedekleyin: `docker run --rm -v {BIRIM}:/v -v $PWD:/y alpine tar czf /y/{AD_KUCUK}-yedek.tgz -C /v .` |
| Dışarıya ne gider? | {DISARI} |
| Kap güvenliği | Kök dosya sistemi salt okunur, Linux yetkileri kapalı, yetki yükseltme yok, bellek ve süreç sınırlı (`compose.yml`). |
| Güncelleme | `.env`'de `SURUM`'u yeni sürüme yazın → `docker compose pull && docker compose up -d` (internetsiz: yeni imaj arşivini `docker load`). Veri birimi korunur. |
| Claude bağlantısı (MCP) | Varsayılan **kapalı** (`MCP_ENABLED=false`). Açılırsa erişim anahtarla; ayrıntı depodaki `docs/MCP.md`. |

Ayrıntılı sunucu notları ve kurum hesabıyla giriş (OIDC): depodaki [{SUNUCU_BELGESI}](https://github.com/ysfdurak/{DEPO}/blob/main/{SUNUCU_BELGESI}).

## 6. Kullanıyorsanız haber verin (isteğe bağlı)

Uygulama kendiliğinden bildirim göndermez. Kurumunuzda kullanıyorsanız [bir e-posta](mailto:iletisim@ysfdurak.com?subject={AD_URL}%20kurumda%20kullan%C4%B1l%C4%B1yor)
bizi sevindirir ve güvenlik güncellemelerinden haberdar olmanızı sağlar.

## 7. Lisans

PolyForm Shield 1.0.0: kişisel, okul ve kurum içi kullanım ücretsizdir ve izin gerektirmez; satış ve rakip ürün yazılı
izne bağlıdır (`LICENSE.md`).

---

## English summary

{AD} runs on your own server with Docker; data stays in the `{VERI}` volume on your network. Download the install kit
from [Releases](https://github.com/ysfdurak/{DEPO}/releases), copy `.env.ornek` to `.env` and fill in the required
settings, then `docker compose up -d` and put an HTTPS reverse proxy in front (the app listens on `127.0.0.1:{PORT_DIS}`).
No internet needed: load the image archive with `docker load`. Each release is smoke-tested in CI in a container with
no network, a read-only root and no Linux capabilities. MCP (Claude connection) is off by default. Nothing is sent out
unless you configure it. Licence: PolyForm Shield 1.0.0 (free for personal, school and internal use).
