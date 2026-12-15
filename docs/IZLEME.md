# Kesinti izleme nasıl çalışıyor?

## Kısaca

GitHub her 10 dakikada bir `scripts/saglik-kontrolu.mjs` dosyasını çalıştırır. Betik sitedeki bütün canlı adresleri dışarıdan açmayı dener:

- Sitenin kendisi (TR, EN, site haritası)
- Henüz proje kartı olmayan canlı uygulamalar (Diyalog, Kıvılcım)
- Sunucunun test adresi `app.ysfdurak.com`
- `projects.ts` içindeki her projenin `url` ve `urlEn` adresi
- Sunucuda çalışan projelerin `health` adresi (Pusula ve Destek Merkezi için `/healthz`)

Bir adres sorunluysa GitHub'da **"🔴 Kesinti: <proje>"** başlıklı, `kesinti` etiketli bir issue açılır. GitHub bunu sana e-postayla bildirir. Adres yeniden çalışınca issue'ya "Düzeldi, kesinti süresi ~X dakika" yorumu düşer ve kayıt kendiliğinden kapanır.

## Neden bu yöntem?

| Seçenek | Neden seçilmedi / seçildi |
| --- | --- |
| Sunucuya Uptime Kuma kurmak | Sunucu çökerse izleyen de çöker; tam da haber almak istediğin anda sessiz kalır |
| UptimeRobot vb. dış servis | Çalışır ama ayrı hesap, ayrı panel; ayarlar kodda durmaz |
| **GitHub Actions (seçilen)** | Sunucunun dışında çalışır, açık depoda ücretsiz, ayarlar kodda durur; yeni proje `projects.ts`'e eklenince kendiliğinden izlenir |

## Yanlış alarmı önleyen kurallar

- Bir adres **3 kez** (15 sn arayla) denenir; tek seferlik ağ dalgalanması alarm üretmez.
- 15 saniyede cevap vermeyen adres "sorunlu" sayılır. 5 saniyeden uzun süren cevap 🟡 "yavaş" olarak raporda görünür ama alarm üretmez.
- **Doğru yere varıldı mı:** Yönlendirmelerden sonra varılan alan adı, beklenenle aynı olmalı. Örneğin `pusula.ysfdurak.com` portföy sayfasına ya da başka bir siteye yönlendirip 200 dönerse yine de 🔴 sayılır.
- **Doğru sayfa mı:** Her projenin sayfa başlığında (`<title>`) `projects.ts` → `isaret` metni aranır (ör. `'Pusula'`). Boş sayfa, sunucunun varsayılan sayfası ya da hata sayfası 200 dönse bile yakalanır. `/healthz` ve site haritası gibi başlıksız adreslerde gövdede bir kelime aranır.
- Yeni proje eklerken `url` ile birlikte `isaret` de yaz. Unutursan PR'daki **Site kontrolü** işi kırmızı olur.
- Henüz proje kartı olmayan canlı uygulamalar (Diyalog, Kıvılcım) betikteki `SABIT` listesinde izlenir; kartı eklenince oradan çıkar.
- **Denemek için:** Actions → "Sağlık kontrolü" → Run workflow → "issue açılsın mı" kutusunu kapat. Rapor çıkar, issue açılmaz.

## Nereden bakarım?

- **Anlık durum:** GitHub → depo → **Actions** → "Sağlık kontrolü" → son çalıştırma. Özet sayfasında tüm adreslerin tablosu ve cevap süreleri var.
- **Geçmiş kesintiler:** **Issues** → `kesinti` etiketi (kapalılar dahil). Her kayıt başlangıç zamanını ve süreyi gösterir.
- **Elle çalıştırmak:** Actions → "Sağlık kontrolü" → **Run workflow**.

## Bilmen gerekenler

- **60 gün kuralı:** Depoda 60 gün hiç değişiklik olmazsa GitHub zamanlanmış işleri durdurur ve e-postayla haber verir. O e-posta gelirse Actions sekmesinden tek tıkla yeniden aç.
- **Zamanlama kayabilir:** GitHub yoğun saatlerde 10 dakikalık işi birkaç dakika geciktirebilir. Portföy için yeterli; saniyelik izleme gerekmez.
- **Cloudflare bot koruması:** Bir gün tüm adresler aynı anda `HTTP 403` verirse bu genelde kesinti değil, Cloudflare'in GitHub sunucularını bot sanmasıdır. Cloudflare → Security → WAF'ta `ysfdurak-saglik-kontrolu` kullanıcı ajanına izin kuralı eklenir.
- **E-posta gelmiyorsa:** GitHub → Settings → Notifications → "Issues" bildirimlerinin e-postaya açık olduğunu ve depoyu "Watch" ettiğini kontrol et.

## Zamanlanmış iş izleme (Aralık 2026)

GitHub, 60 gün etkinlik olmayan depoda zamanlanmış iş akışlarını sessizce kapatır. `scripts/is-izleme.mjs` (iş akışı "Zamanlanmış iş izleme", her gün 07:37 TR) `araclar/guvenlik/depolar.txt`'teki bütün depolarda zamanlanmış iş akışlarına bakar:

- Durumu `active` değilse (ör. `disabled_inactivity`) ya da son zamanlanmış çalışma beklenenden eskiyse (günlük iş 2 gün, haftalık 8 gün, aylık 32 gün) "⏸ Durdu: <depo · iş>" issue'su açar (etiket `durdu`), düzelince kapatır.
- Yeni eklenen ya da zamanlaması yeni değişen iş, ilk süre dolana kadar sayılmaz.
- Yeniden açmak: issue'daki bağlantı → **Enable workflow** → **Run workflow**.
- Yerelde deneme: `GH_CLI=1 ISSUE_AC=false node scripts/is-izleme.mjs`

## Cloudflare zamanlayıcısı (Aralık 2026)

GitHub'ın zamanlayıcısı saatlerce gecikebiliyor: 14–15 Aralık 2026'da yukarıdaki kontrol 18 saat hiç çalışmadı, bu arada
beş uygulama (Arıza, Nabız, Kalkan, Zimmet, Pusula) en az 10 dakika dışarıdan 521 verdi ve hiçbir alarm çıkmadı. Kaplar
sağlam olduğu için sunucudaki nöbetçi de görmedi (içeriden yoklar). Bu yüzden aynı kontrol ikinci kez, sitenin kendi
Worker'ında (`worker/saglik.js`, `wrangler.jsonc` → `triggers.crons`) **5 dakikada bir** Cloudflare'den çalışır.

- Hedefler aynı listeden gelir (`scripts/saglik-hedefler.mjs` ← `projects.ts`); yalnız `ysfdurak.com`'un kendisi
  çıkarılır (Worker düşerse zamanlayıcı da çalışmaz; onu GitHub'daki kontrol görür). İki kontrol birbirini yedekler.
- Düşen adres 10 sn arayla iki kez daha denenir; ücretsiz planın 50 alt istek sınırı için kontrol en çok 42 istek kullanır.
- Durum tek bir `kesinti` etiketli issue'da tutulur ("🔴 Kesinti (dış izleme): N adres"): açılınca, liste değişince ve
  kapanınca telefona ntfy bildirimi gider; aynı kesinti her 5 dakikada yeniden bildirilmez.

**Kurulum (bir kez, Cloudflare paneli):** Workers & Pages → `ysfdurak-com` → Settings → Variables and Secrets → Add,
tür **Secret**:

| Ad | Değer |
| --- | --- |
| `NTFY_URL` | Nöbetçinin konusu: sunucuda `sudo grep ^NOBETCI_URL /etc/ysf-nobetci.env` çıktısındaki `https://ntfy.sh/...` |
| `GITHUB_TOKEN` | İnce ayarlı anahtar: yalnız `ysfdurak/ysfdurak.com`, **Issues: Read and write** |

İkisi de yoksa Worker yalnız günlüğe yazar. `GITHUB_TOKEN` olmadan bildirim gitmez (durum tutulamadığı için her
5 dakikada aynı alarmı göndermemek adına). Günlük: Workers → `ysfdurak-com` → Logs (her çalıştırmada
"dış izleme: 30/30 çalışıyor" satırı). Test: `node --test scripts/saglik-hedefler.test.mjs`.

## Kesinti olunca ilk bakılacaklar

```bash
ssh ysf
sudo docker ps                       # konteyner çalışıyor mu, "unhealthy" mi?
sudo docker logs --tail 50 pusula    # son hata satırları (pusula yerine ilgili konteyner)
cd ~/ysfdurak.com/sunucu/altyapi && sudo docker compose up -d   # altyapıyı yeniden kaldır
```

Cloudflare'de çalışan uygulamalar (Zaman Etüdü, Duruş, İvme, Aday, İngilizce Atölyesi) sunucuya bağlı değildir. Onlarda sorun varsa Cloudflare → Workers & Pages → ilgili proje → son dağıtımın durumuna bakılır.

## Mülakatta nasıl anlatırım?

"Sitedeki tüm uygulamaları sunucunun dışından, 10 dakikada bir izleyen bir kontrol kurdum. Kesinti olursa otomatik kayıt açılıyor, düzelince süresiyle kapanıyor. Böylece hangi uygulamanın ne kadar ayakta kaldığını da kayıt altında tutuyorum."

## Site kontrolü (PR'larda)

`.github/workflows/site-kontrolu.yml` her PR'da ve `main`'e gönderimde çalışır:

1. Siteyi derler (`npm run build`). Derleme hatası varsa iş kırmızı olur.
2. `scripts/baglanti-kontrolu.mjs`: derlenen sayfalardaki her iç bağlantı (`/tr/...`, görseller, `#bölüm`) bir dosyaya, `_redirects` kuralına ya da sayfadaki bir id'ye karşılık gelmeli.
3. `scripts/saglik-kontrolu.mjs --liste`: canlı adresi olan her projede `isaret` var mı.
