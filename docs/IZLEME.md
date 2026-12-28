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
- **Üst üste 3 başarısız (19 Aralık 2026):** işin son 3 bitmiş çalışmasının hepsi başarısızsa (iptal ve atlanan sayılmaz) "🔴 Üst üste 3 başarısız: <depo · iş>" issue'su açılır. İş "çalışıyor" göründüğü hâlde her gece kırmızı bitiyorsa (istatistik arşivi: gizli anahtar yoktu, 15 Aralık'tan beri) eski denetim bunu görmüyordu. İzleme işinin kendisi bu kuralın dışındadır: bulgu varken bilerek kırmızı biter, kendi geçmişini saysaydı bir daha yeşile dönemezdi.
- **Gizli depolar:** envanterde türü `gizli` olan depolar (istatistik, unite-atolyesi) iş akışının kendi jetonuyla okunamaz. Depoya `IZLEME_TOKEN` gizli anahtarı (yalnız Actions read ve Contents read) eklenirse onlar da izlenir; eklenmezse günlükte "Bakılamayan depolar" satırında adlarıyla yazar.
- **Dosya ana dalda yoksa (23 Aralık 2026):** `kaynak` dalına bakılır (Kesit). Oradaki zamanlanmış iş takvimde `depo@kaynak` diye yazılı olmalıdır; GitHub'ın zamanlayıcısı yalnız ana dala baktığı için başka türlü hiç başlamaz. İki dalda da yoksa iş zamanlanmış değildir ve "bakılamadı" sayılmaz.
- Yeniden açmak: issue'daki bağlantı → **Enable workflow** → **Run workflow**.
- Yerelde deneme: `GH_CLI=1 ISSUE_AC=false node scripts/is-izleme.mjs`

## Ölçüm sağlığı (18 Aralık 2026)

**Sorun:** Ölçüm panelinde iki gün sıfır ziyaret görüldü. Bu "kimse gelmedi" de olabilirdi, "ölçüm koptu" da; ayırt etmek için tarayıcıdan elle bakmak gerekti. Kesinti izleme yalnız "site açılıyor mu"ya bakıyordu: site açılıp ölçüm sessizce kopabilir (en olası yol: satır içi betiğin CSP özeti değişip `olcumKuyruk` satırının engellenmesi).

**Çözüm: iki yönden izleme**

```
Ölçüm sağlığı iş akışı (07:13 ve 19:13 TR + site yayını bitince)
  1. POST /v1/sentetik/baslat (anahtarla) → çalışma no (15 dk geçerli)
  2. Gerçek Chromium: her ölçülen proje → <adres>?olcum=sentetik&c=<no>
       olcum.js işareti görür → POST /v1/sentetik {proje, no, ekran, sürüm}
       sunucu: açık bir çalışmaya bağlıysa "sentetik" tablosuna yazar (olay tablosuna asla)
  3. GET /v1/sentetik/sonuc?c=<no> (anahtarla) → hangi projeler ulaştı
  4. Ulaşmayan proje (bir kez yeniden denenir) → "olcum-kesintisi" issue'su (e-posta); düzelince kapanır

Sunucudaki bekçi (saatlik): 26 saattir hiç sentetik kayıt yoksa ntfy + e-posta (günde bir)
  → iş akışı durdurulsa ya da GitHub'da bozulsa da fark edilir
```

- **Sabah özeti (08:00 TR):** dünün ziyaretçi sayıları her gün aynı ntfy kanalına gider, kimse gelmese de. Gelmediyse servis ya da kanal bozuktur (`sunucu/olcum/src/gunluk.js`).
- **Panel:** `/yonetim` ana tablosunda "Ölçüm testi" sütunu: proje başına son başarılı test (✓ 3 sa önce / ✗ 30 sa önce). Bekçi kesinti görürse tablonun üstünde uyarı çıkar: o projede sıfır ziyaret güvenilir değildir.
- **Sayımlara karışmaz:** sentetik kayıtta kimlik yok; olay tablosuna, ziyaretçi sayısına, huniye girmez (`test/sentetik.test.js`).
- **Sahte kayıt kesintiyi gizleyemez:** tarayıcıdan gelen kayıt yalnız iş akışının anahtarla açtığı ve 15 dakikadan yeni çalışmaya bağlıysa yazılır.
- **Issue'daki "neden":** `olcum.js sayfada çalışmıyor` (yüklenmedi/CSP), `sunucuya istek gitmedi` (CSP connect-src), `sunucu reddetti: HTTP 400/403` (proje adı ya da adres denetimi), `sayfa açılamadı`, `test çalışması açılamadı` (sunucu kapalı ya da anahtar iki tarafta farklı).
- **Kapsam:** `sunucu/olcum/projeler.json`'da adresi olan ve kendi ölçümü olmayan bütün projeler (site dahil). Pusula kendi ölçümünü kullanır: panelde onun satırında yalnız "özet okunuyor / okunamıyor" görünür (bağlantı ve anahtar sağlam mı); Pusula'nın kendi olay kaydı bu testle denetlenmez. "Söz" projelerinde (Duruş, Sırdaş…) ölçüm yoktur.
- **Cloudflare'de ayırt etmek:** iş akışının tarayıcı kimliğinde `ysfdurak-olcum-saglik` geçer; Cloudflare Analytics'te bu kimlik filtreyle çıkarılabilir.
- **Sınır:** Gerçek ziyaretçilerin bir kısmının sayılmaması (kısmi kayıp) bununla görünmez. Bu, trafik günde 50–100 görüntülemeyi geçince Cloudflare'in sunucu tarafı sayımıyla oran karşılaştırması olarak eklenecek; bugünkü trafikte kendi ziyaretlerimiz gerçek trafiği bastırıyor.

**Kurulum (bir kez):**
1. Sunucuda anahtarı üret ve servisi yeniden başlat: `bash ~/ysfdurak.com/sunucu/kurulum-olcum.sh`
2. Anahtarı oku: `grep '^OLCUM_SENTETIK_ANAHTARI=' ~/ysfdurak.com/sunucu/olcum/.env | cut -d= -f2`
3. GitHub → ysfdurak.com → Settings → Secrets and variables → Actions → New repository secret: ad `OLCUM_SENTETIK_ANAHTARI`, değer 2. adımdaki.
4. Actions → Ölçüm sağlığı → Run workflow (issue_ac: false) ile dene; sonra panelde "Ölçüm testi" sütunu ✓ olmalı.

Anahtar tanımlı değilken iş akışı uyarı verip atlar, sunucudaki uçlar 404 döner, bekçi hiç kayıt görmediği için sessizdir.

Yerelde deneme: `OLCUM_SENTETIK_ANAHTARI=... ISSUE_AC=false python3 scripts/olcum_saglik.py` · testler: `sunucu/olcum/test/sentetik.test.js`, `sunucu/olcum/test/tarayici_sentetik_test.py`, `scripts/test_olcum_saglik.py`.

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

## Ana dalda kırmızı işler (sabah taraması, 26 Aralık 2026)

`node scripts/ana-dal-kirmizi.mjs` bütün portföy depolarının ana dalında (Kesit'te `kaynak` da) her iş akışının son koşusuna bakar ve kırmızı olanları listeler. Sabah görevi her gün çalıştırır; hiçbir şey yazmaz, issue açmaz.

- "Zamanlanmış iş izleme" ancak üst üste üç kırmızıda issue açar. Bu tarama tek gecelik kırmızıyı da ertesi sabah gösterir.
- "sonraki koşu yeşil": son 24 saatte kırmızı var ama ardından yeşil koşu gelmiş. Yeşil koşu asıl işi atlayan yedek olabilir; kırmızı koşuya bak.
- "OKUNAMADI" satırındaki depolar temiz sayılmaz.

## Yayın ve paket (günlük, 27 Aralık 2026)

`python3 araclar/portfoy/canli.py` her gün portföy otomasyon denetiminin içinde koşar. Sonuç aynı issue'da en çok 10 satırdır; sorun yoksa özet cümlesinde kalır.

- **Yayın:** ana daldaki son yeşil sürümün birkaç betik dosyası canlıdakiyle karşılaştırılır. Sayfa açılmaz, ziyaret sayılmaz. Yayından önce derlenen projede Cloudflare derlemesinin sonucuna bakılır. Pusula, Destek Merkezi, Termin, Nabız Analiz, Otopano ve WDL henüz karşılaştırılamıyor (nedenleri `araclar/portfoy/canli.json`).
- **Kesit SQL, Python, Power BI:** `kaynak`ta birleşip bir gündür `main`e gelmeyen site değişikliği yazılır.
- **Altın sorular:** ana dalında altın sorusu olan projede canlı çekirdek her gün başka 5 soruyla sınanır (bugün yalnız Zaman Etüdü tanımlı; soruları ana dala girince başlar).
- **Paket:** sitede olup son Release'te olmayan sonuç düzeltmeleri (`kit_geride.py`). Hata defterinde yazılı ya da başlığından anlaşılan "sonuç düzeltmesi"dir; ötekiler "belirsiz" satırındadır.
- **Kırmızı** yalnız iki durumda: canlı sürüm geride ve sınır aşıldı (statik 60, sunucu 120 dakika) ya da canlı soru yanlış. Siteye ulaşılamaması kırmızı değildir, satır olarak yazılır.
