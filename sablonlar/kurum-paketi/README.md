# Kurum paketi

Sunucuda çalışan her projenin "kurumda kurulabilir" olması için ortak parçalar. Kurulum kiti (`../kurulum-kiti`) projenin
nasıl kurulacağını ve kurumdan nasıl haber alınacağını anlatır; bu paket kurulan uygulamanın kurumun sistemleriyle nasıl
konuşacağını (giriş, veri alışverişi), nasıl korunacağını (yedek, sürüm geçişi) ve kaç kişiyi taşıdığını (yük testi) standartlaştırır.

Parçalar projelere **kopyalanır** (bağımlılık değil): her kopyanın ilk satırı kaynağını yazar. Değişiklik önce burada yapılır,
testi burada geçer, sonra kopyalara taşınır.

| Parça | Dosya | Ne yapar | Test |
|---|---|---|---|
| Excel'e aktarma | `node/csv.js` | BOM'lu, noktalı virgüllü, formül önlemli CSV | `test/paket.test.mjs` |
| Web kancası | `node/kanca.js` | Olayları kurumun sistemine imzalı JSON ile gönderir | `test/paket.test.mjs` |
| Kurum girişi | `node/oidc.js` | OpenID Connect (Entra ID, Google Workspace, Keycloak, Okta) | sahte sağlayıcı + sertifikalı `oidc-provider` |
| Yedek | `node/yedek.mjs` | Çalışırken tutarlı yedek, doğrulama, geri yükleme | `test/paket.test.mjs` |
| Yük testi, katman 1 | `yuk/tarayici.py` | Gerçek tarayıcılar, rol senaryoları, düşünme süreleri | projede `tests/yuk/senaryo.py` |
| Yük testi, katman 2 | `yuk/oynat.mjs` | Katman 1'in kaydını yüzlerce sanal kullanıcıyla oynatır | projede çalıştırılır |
| Kullanıcı gibi deneyen ajan | `yuk/ajan.py` | Senaryoyla girer, her ekranda uç durumları dener (yük altında) | projede `tests/yuk/senaryo.py` |

Testler: `node --test sablonlar/kurum-paketi/test/paket.test.mjs` · Sertifikalı sağlayıcıyla: `cd sablonlar/kurum-paketi && npm i --no-save oidc-provider@9 && node test/gercek-idp/dogrula.mjs` · Gerçek Keycloak 26 ile (CI'da Docker): `test/gercek-idp/keycloak.mjs`

## Hangi proje neyi aldı (Aralık 2026, pilotlar)

| | Kalkan | Zimmet | Nabız | Arıza Defteri | Emanet |
|---|---|---|---|---|---|
| Excel'e aktarma | risk kaydı, DÖF | envanter, hasar sicili | etiketler, OEE | dönem özeti | vardı (risk, eğitim) |
| Kurum girişi (OIDC) | ✓ (gruptan rol, ilk girişte hesap) | ✓ (yalnız önceden eklenen amir/yönetici) | bilerek yok ↓ | yok (makineler arası API) | yok (tek kullanıcılı analiz) |
| Web kancası | bildirim, DÖF | kullanım dışı ekipman | etiket | — | — |
| Yedek aracı | ✓ | ✓ | ✓ | ✓ | ✓ (`python -m emanet.yedek`) |
| Sürüm geçişi testi | 0.2.0 → 0.3.0 | 0.2.0 → 0.3.0 | 0.2.0 → 0.3.0 | 0.2.0 → 0.3.0 | 1.0.0 → 1.1.0 |
| Yük testi | ✓ 500 kullanıcı | ✓ 500 | ✓ 500 | Nabız üzerinden | ✓ (100'de rahat, 500'de yavaş ↓) |
| `/healthz` sürüm + çalışma süresi | ✓ | ✓ | ✓ | ✓ | ✓ |

**Nabız'da OIDC neden yok?** Nabız'ı vardiyada operatörler telefondan kişi kodu + PIN ile kullanır. Depo operatörlerinin
çoğunun kurumsal hesabı (M365, Google) yoktur; kişi listesinde e-posta alanı da yok. OIDC eklemek kâğıt üstünde "kurumsal"
görünür ama sahada kimsenin kullanamayacağı bir düğme olur. Şef ve teknisyenler için gerekirse eklenir (kişi kodu ↔ e-posta eşlemesiyle).

## 1. Excel'e aktarma (`csv.js`)

Türkçe bölge ayarlı Excel bir CSV'yi çift tıkla açarken üç şey bekler: **UTF-8 BOM** (yoksa "Ş" "Å" olur), **noktalı virgül**
ayraç (virgül ondalık işaretidir) ve **ondalık virgül** (2,5). Satır sonu CRLF.

**Formül enjeksiyonu (OWASP "CSV injection")**: bir çalışan açıklamaya `=HYPERLINK("http://kotu.site","tıkla")` yazarsa, yöneticinin
Excel'i bunu formül olarak çalıştırır. Çözüm: `= + - @`, sekme ya da satır başıyla başlayan **metin** hücresinin önüne `'` konur.
Sayı ve yalnız sayı olan metin (`-5`, `1.250,75`) olduğu gibi kalır: formül değildir, önek koymak Excel'de sayıyı metne çevirirdi.

Kural: dışa aktarma okuma yetkisiyle aynı yetkiyi ister (Kalkan'da çalışan risk kaydını indiremez → 403, testli).

## 2. Web kancası (`kanca.js`)

Kurum "DÖF açılınca Teams'e düşsün", "ekipman kullanım dışı kalınca bakım iş emri açılsın" der. Her entegrasyonu ayrı yazmak
yerine uygulama olayı tek biçimde gönderir; kurum alıcı tarafta (Power Automate, n8n, kendi ara katmanı) ne yapacağına karar verir.

```
POST <KANCA_URL>
X-Olay: dof_acildi
X-Olay-Kimligi: 6f1c…            ← alıcı tekrarı bununla eler
X-Imza: sha256=<HMAC-SHA256(KANCA_SIRRI, gövde)>
{"id":"6f1c…","tur":"dof_acildi","zaman":"2026-12-02T10:00:00.000Z","proje":"kalkan","surum":"0.3.0","veri":{…}}
```

Alıcı imzayı doğrulamalıdır (Node örneği):
```js
const beklenen = 'sha256=' + createHmac('sha256', SIR).update(hamGovde).digest('hex');
if (!timingSafeEqual(Buffer.from(req.headers['x-imza']), Buffer.from(beklenen))) return 401;
```

Teslim: 5 sn zaman aşımı, başarısızsa 1, 5, 15, 60 sn sonra yeniden (5 deneme), sonra saatte bir. **Kuyruk kalıcıdır**
(sürüm 2, Aralık 2026): `depo` olarak kurum veritabanı verilir; olay önce `kanca_kuyruk` tablosuna yazılır, teslim edilince
silinir. Sunucu yeniden başlarsa ya da alıcı saatlerce kapalı kalırsa olay kaybolmaz; 24 saat teslim edilemeyen olay `olu`
işaretlenir (silinmez, 30 gün durur; `kanca.bekleyen()` ile görülür). Alıcı yine `X-Olay-Kimligi` ile tekrarı elemeli:
teslim edilip yanıtı kaybolan olay bir kez daha gelebilir. `depo` verilmezse kuyruk bellektedir (demo alanları).
İstek, kanca gönderimini beklemez (olay sıraya konur, yanıt hemen döner).

**Kişisel veri**: veriye yalnız işin gerektirdiği alan konur. Kalkan bildiren adını göndermez (ramak kala bildirimi anonim
olabilmeli); Nabız yalnız kurum verisindeki etiketi gönderir (demo alanları gitmez).

## 3. Kurum hesabıyla giriş (`oidc.js`)

```
Kullanıcı ──► GET /api/giris/oidc ──302──► Kimlik sağlayıcı (state, nonce, PKCE code_challenge)
                                             │ kullanıcı kurum hesabıyla girer (MFA orada)
          ◄──302── /api/giris/oidc/donus?code=…&state=…
sunucu ──(TLS, istemci sırrı + code_verifier)──► token ucu ──► id_token
         iss, aud, azp, exp, iat, nonce denetlenir → e-posta + gruplar → uygulama rolü → uygulamanın kendi oturum çerezi
```

- **PKCE + state + nonce**: kod çalınsa da kullanılamaz (verifier sunucuda), başka bir girişin dönüşü kabul edilmez (state tek
  kullanımlık, 10 dk), jeton bu girişe aittir (nonce).
- **`state` neden çerezde de aranıyor?** Sunucudaki liste "bu giriş bizde başladı" der, "bu tarayıcıda başladı" demez. Çerez
  olmadan saldırgan kendi yarım giriş bağlantısını başkasına açtırıp onu kendi hesabıyla içeri alabilir (giriş CSRF'i).
- **İmza neden doğrulanmıyor?** id_token tarayıcıdan değil, sunucunun TLS ile konuştuğu token ucundan gelir. OIDC Core 1.0
  §3.1.3.7/6 bu durumda TLS sunucu doğrulamasının imza yerine geçebileceğini söyler. Bu yüzden `OIDC_ISSUER` https olmak
  zorundadır ve `NODE_TLS_REJECT_UNAUTHORIZED` kapatılmamalıdır. (JWKS ile imza doğrulama bir kütüphane ya da 150 satır
  kripto kodu demek; kazancı bu akışta yok.)
- **Kiracıya özgü issuer**: Entra'da `https://login.microsoftonline.com/<kiracı-kimliği>/v2.0`. `common` kullanılırsa
  issuer denetimi başka kiracıdan gelen jetonu ayırt edemez.
- **Rol**: `OIDC_ROLLER=Grup=rol,...` sırayla ilk eşleşen. Kalkan'da eşleme varsa kişi ilk girişte açılır, rolü her girişte
  gruptan güncellenir (BT gruptan çıkarınca yetki de gider). Eşleme yoksa yalnız önceden eklenen kişi girer, rol uygulamadaki kayıttır.
  Zimmet'te kişi kaydı sicil ister; OIDC yalnız kimliği doğrular, kişi `tools/kullanici.js` ile önceden eklenir.
- OIDC ile açılan hesabın parola alanı `oidc`'dir: parola doğrulaması bu değeri hiçbir zaman kabul etmez.

**Kurum BT'sinin yapacağı (Entra ID)**: Uygulama kaydı → Yeniden yönlendirme URI'si (Web) `<APP_URL>api/giris/oidc/donus` →
Sertifikalar ve gizli diziler → yeni istemci sırrı → Belirteç yapılandırması → "groups" talebi (Güvenlik grupları) → kiracı
kimliği, istemci kimliği ve sır `.env`'e. Google Workspace grup talebi göndermez: orada `OIDC_ROLLER` boş bırakılır, roller uygulamada verilir.

Doğrulama: modül hem kendi sahte sağlayıcımızla (olumsuz durumlar: yanlış aud, nonce, iss, süresi geçmiş jeton, yanlış sır,
tekrar kullanılan state) hem OpenID Foundation sertifikalı `oidc-provider` 9.x ile uçtan uca denendi.

## 4. Yedek (`yedek.mjs`)

```bash
docker compose exec kalkan node tools/yedek.mjs al /data/yedek      # çalışırken; en yeni 14 yedek kalır (YEDEK_SAKLA)
docker compose exec kalkan node tools/yedek.mjs dogrula /data/yedek/kalkan-yedek-20261202-0300.db
docker compose stop kalkan && docker compose run --rm kalkan node tools/yedek.mjs geri-yukle /data/yedek/<dosya> && docker compose start kalkan
```

- **VACUUM INTO**: WAL kipindeki çalışan veritabanının dosyasını `cp` ile kopyalamak yarım işlem yakalayabilir. VACUUM INTO tek
  okuma işlemi içinde tutarlı, sıkıştırılmış kopya yazar. Yedek alındıktan sonra `integrity_check` ile doğrulanır.
- **Geri yükleme**: mevcut veri silinmez, `<db>.eski-<zaman>` olarak saklanır; `-wal` ve `-shm` kaldırılır (yoksa SQLite eski
  günlüğü yeni dosyaya uygulamaya kalkar).
- **Tatbikat**: yedeği olmayan değil, geri yüklemeyi denememiş kurum veri kaybeder. Her projede `tests/surum-gecisi.test.js`
  yedek al → veriyi sil → geri yükle → aynı satır sayıları döngüsünü CI'da her commit'te çalıştırır.

## 5. Sürüm geçişi testi

Her projede `tests/veri/surum-<canlı sürüm>.db`: canlıdaki sürümün **kendi koduyla** (git worktree, `origin/main`) üretilmiş
veritabanı. Test, yeni kodun bu dosyayı açtığını (göçler uygulanır) ve hiçbir tablodan satır kaybolmadığını denetler.
Yeni sürüm çıkarken: önceki sürümün fikstürünü üret, ekle; eskileri bırak (kurum iki sürüm atlayabilir).

## 6. Yük testi (iki katman)

Kullanıcının isteği "ekranı kullanıyor gibi, gerçek kullanıma yakın". İstek sayan araçlar (k6, ab) bunu yapmaz: sayfa açılışını,
bir düğmenin ardından gelen 5 API çağrısını, kullanıcının okuma süresini bilmezler. Gerçek tarayıcıyla 500 kullanıcı ise bir
makineye sığmaz. Çözüm iki katman:

1. **`yuk/tarayici.py`**: 10-20 gerçek Chromium, her biri bir rol (çalışan telefonda bildirir, uzman masada DÖF açar), adımlar
   arasında 2-12 sn düşünme. Adım başına p50/p95 ve konsol/4xx/5xx hatası. Her rolün ilk kullanıcısının ekran trafiği HAR'a kaydedilir.
2. **`yuk/oynat.mjs`**: HAR'ları rol ağırlığıyla (8 çalışana 1 uzman) yüzlerce sanal kullanıcıya dağıtır. Her biri kendi çerez
   kavanozuyla (ayrı deneme alanı) diziyi kayıttaki beklemelerle oynatır, yanıtta gelen kimlikleri (POST → `E-a95…`) sonraki
   isteklere taşır, `--yeni-kimlik istemciId` ile tekrar eleme alanlarını yeniler. Sunucunun belleğini (`--pid`) saniyede bir okur.

Canlı VPS'te değil, **aynı bellek sınırıyla** yerelde çalıştırılır (`node --max-old-space-size` ~ konteyner sınırının yarısı;
Node konteynerde yığını cgroup sınırına göre kendisi ayarlar). Tek IP'den 500 kullanıcı hız sınırına takılır: `YUK_TESTI_ANAHTARI`
tanımlıyken `X-Yuk-Testi` başlığıyla gelen istek sınırlara girmez (anahtar yalnız test süresince; açıkken sunucu uyarı yazar).

```bash
# 1) sunucu (yerel, kurum benzeri sınırlar)
YUK_TESTI_ANAHTARI=$(openssl rand -hex 32) DEMO_MAX=1000 node --max-old-space-size=192 server/index.js &
# 2) tarayıcı katmanı: 15 kullanıcı, 2 dk, rol başına HAR
python ../ysfdurak.com/sablonlar/kurum-paketi/yuk/tarayici.py --adres http://127.0.0.1:8080/ --senaryo tests/yuk/senaryo.py \
  --kullanici 15 --sure 120 --anahtar $ANAHTAR --har 'tmp/yuk-{rol}.har'
# 3) oynatma: 500 kullanıcı 60 sn'ye yayılarak
node ../ysfdurak.com/sablonlar/kurum-paketi/yuk/oynat.mjs --har tmp/yuk-calisan.har:8,tmp/yuk-uzman.har:1 \
  --adres http://127.0.0.1:8080/ --kullanici 500 --yayilma 60 --anahtar $ANAHTAR --yeni-kimlik istemciId --pid $(pgrep -f server/index.js)
```

### Pilotlarda yük testinin bulduğu gerçek hatalar (Aralık 2026)

Teknik testler (birim, API, tarayıcı duman) bunların hiçbirini yakalamamıştı:

| Proje | Belirti | Asıl neden | Düzeltme |
|---|---|---|---|
| Kalkan, Zimmet | 100 eşzamanlı ziyaretçide `database is not open`, %4 HTTP 500 | 40'tan fazla deneme alanı açılınca en eskisi kapatılıyordu; o alanı az önce almış, gövdesini `await` ile okuyan istek kapanmış veritabanına yazıyordu | İlk deneme 5 sn gecikmeli kapatma: 2 tur stres testinde bekleyen bağlantı binlere çıktı, bellek 579 MB (sınır 384). Doğrusu **sayaç**: yanıt bitene kadar alan "kullanımda", fazlası yalnız boştakilerden kapanır. Açık alan sınırı 40 → 100 (p95 73 → 18 ms, bellek 171 → 215 MB) |
| Emanet | Aynı desen (40 bağlantı, iş parçacığında kullanılan bağlantı kapanabiliyordu) | Aynı | Aynı sayaç; kullanımdaki kopya silinmez |
| Nabız, Arıza Defteri | 500 kullanıcıda bellek 467 MB (Nabız sınırı 320 MB) → konteyner öldürülürdü | `istanbulGunu()` her çağrıda yeni `Intl.DateTimeFormat` (ICU, yerel bellek) kuruyordu; çöp toplayıcı JS yığınını boşaltsa da parçalanan yerel bellek işletim sistemine dönmüyordu (alan başına ~1,8 MB) | Türkiye sabit UTC+3: `new Date(t + 3h).toISOString()`. 151 MB. `tests/zaman.test.js` kodda çağrı başına `Intl` kurulmasını yasaklar |

Yük testi aracının kendi tuzakları (senaryo yazarken):
- Tek sayfalık uygulamada sayfa zaten `#/bildir`'deyken `goto('#/bildir')` hashchange doğurmaz; ekran bir önceki adımın
  sonucunda kalır. Aynı adresse `reload()`.
- Rol seçim sayfasında da `main h1` var: rol kartına basınca rolün ana sayfası açılana (çerez yazılana) kadar bekle, yoksa
  sonraki ekran varsayılan rolle çizilir ve sunucu 403 döner (Kalkan'da önce ürün hatası sanıldı).
- Playwright `record_har_content="omit"` istek gövdelerini de boşaltır: "embed" kullan.
- `cd x && nohup node … &` alt kabukta çalışır; `$!` node'un değil alt kabuğun kimliğidir. Eski sunucu ayakta kalır, yeni
  sunucu portu alamaz ve ölçüm eski koda yapılır.

### Sonuçlar (yerel, konteyner bellek sınırıyla; 500 sanal kullanıcı 60 sn'ye yayılarak, rol ağırlıklı)

| Proje | İstek | p50 | p95 | p99 | Hata | En çok bellek / sınır |
|---|---|---|---|---|---|---|
| Kalkan | 86.562 | 1 ms | 6 ms | 16 ms | 0 | 171 / 384 MB |
| Zimmet | 78.290 | 1 ms | 18 ms | 32 ms | 0 | 215 / 384 MB |
| Nabız (+ Arıza Defteri) | 21.790 | 1 ms | 7 ms | 21 ms | 0 | 151 / 320 MB (AD 136 / 256 MB) |
| Emanet | 38.990 | 2,3 sn | 4,1 sn | 7,0 sn | 0 | 613 / 768 MB |

Emanet tek Python sürecinde (bir çekirdek) çalışır: 100 etkin kullanıcıda p95 53 ms, 200'de 517 ms. Senaryodaki "çağrı açan"
her 5-10 saniyede bir çağrı açar; 500 kişide bu 2,5 dakikada 3.700 çağrı demek, gerçek bir depoda günde birkaç yüz çağrı açılır.
Gerçekçi yükte sınır değil; yine de 200+ eşzamanlı etkin kullanıcı beklenen kurumda `workers=2` ve `mem_limit: 1g` önerilir.

### Ortak sunucu testi: 1000 kullanıcı, tek başına ve komşularla (Aralık 2026)

Kural: sunucusu olan her proje 1000 eşzamanlı gerçekçi kullanıcıyı taşımalı ve VPS'teki diğer projeler aynı anda
kullanılırken ne kadar yavaşladığı bilinmeli. Bunu `yuk/ortak/` yapar, GitHub Actions'ta koşar (gece kimsenin bir şey
çalıştırması gerekmez): [`.github/workflows/ortak-yuk-testi.yml`](../../.github/workflows/ortak-yuk-testi.yml).

- **Ne açılır:** `yuk/ortak/projeler.json`'daki her proje kendi Docker imajıyla, VPS'teki bellek sınırıyla (`mem_limit`).
- **İki kip:** `tek` (hedef ve bağımlıları) ve `komsu` (VPS'teki bütün projeler açık, senaryosu olan her komşuya 150 kullanıcı).
- **Kullanıcı modeli:** katman 1 rol senaryosunu gerçek tarayıcıyla kaydeder; katman 2 bunu 1000 kişiye dağıtır. Kişiler 5 dakikaya
  yayılarak gelir (vardiya başı), her biri akışı 3 kez kayıttaki düşünme süreleriyle oynatır. Pusula'nın k6 senaryosu ve kendi
  tohum verisi aynı pencerede koşar.
- **Ölçüm:** uç başına p50/p95/p99 ve hata, kap başına en çok bellek ve ortalama işlemci, kabın bellekten ölüp ölmediği.
- **Bağlantı yolu:** oynatma kaba Docker köprü ağı üzerinden doğrudan gider (VPS'te Caddy de böyle bağlanır). Yayımlanan
  port (`127.0.0.1:port`) docker-proxy'den geçer; Zimmet testinde bu yol ara ara 8–30 sn takıldı, sunucu tarafında 3 sn'yi
  aşan istek yokken p99 25 sn görüldü. Doğrudan bağlantıyla 5 koşuda p99 en çok 401 ms. Eski yol için `DOGRUDAN=0`.
- **Tanı:** hedef kabın PSI (işlemci/bellek/disk bekleme) ve kirli sayfa kaydı `baski.csv`; Node projeleri yük testi
  anahtarı açıkken 5 sn'de bir `TANI` satırı (olay döngüsü, GC, yığın, bağlantı) ve 3 sn'yi aşan istek için `TANI_YAVAS`
  yazar. Ders: istemci yavaş görüyorsa önce sunucu tarafında da yavaş mı diye bak; değilse sorun aradaki yoldadır.
  Yük üreticisi 4 sürece bölünür ve kendi olay döngüsü gecikmesini yazar (doyarsa ölçüm istemcinin olur). `tek` kipte Node
  projelerinin işlemci profili (`--cpu-prof`) özete düşer: darboğaz tahminle değil profille bulunur.
- **Düzeltmeyi birleştirmeden ölçmek:** test dalında `yuk/ortak/dallar.txt` (`emanet=duzeltme-dali,...`) ya da iş akışının
  `dallar` girdisi.
- **Not:** GitHub makinesi 4 çekirdek (VPS 6) ve yük üreticisi aynı makinede: sonuçlar VPS'e göre kötümserdir.
- **Gerçek sunucuda (gece, tek komut):** `yuk/ortak/gece.sh` VPS'te canlı projelere dokunmadan (`yuk-` önekli test kapları, ayrı
  ağ, bitince silinir) her hedefi kademeli (250, 1000) ve sonra komşularla ölçer; Playwright, Node ve k6 Docker imajından gelir.
  Gündüz zamanlanır, sonuç `~/yuk-sonuc/OZET.md`:
  `echo "KOK=$HOME/yuk-sonuc bash $HOME/ysfdurak.com/sablonlar/kurum-paketi/yuk/ortak/gece.sh" | sudo at 03:00`

### Oynatmada iş kuralı reddi ve kişi dağıtımı (Aralık 2026)

Zimmet kurum kipi her gece %2–3 "hata" gösteriyordu: hepsi `POST /api/iade` → 409 "zaten iade edilmiş". Sunucu haklıydı; ölçüm yanlıştı.
İki sebep vardı:

1. **Kayıt körü körüne oynatılıyordu.** Tek veritabanında ekipman paylaşılır; sanal kullanıcının teslim denemesi "ekipman başkasında"
   diye reddedilir (`gecti: false` / `tamam: false`, HTTP 200). Gerçek ekran burada durur, iade düğmesi hiç görünmez; oynatıcı ise kayıttaki
   iadeyi yine gönderiyordu. **`ret_alani`** (projeler.json, `--ret-alani tamam,gecti`): kayıtta `true` dönen alan oynatmada `false` dönerse
   bu bir *iş kuralı reddi*dir (alan uca bağlanır: `/api/teslim/on>gecti,/api/teslim>tamam`; ilk CI koşusunda uçsuz `tamam`,
   sayımın "eksik çıktı" sonucunu da ret saymıştı); o uca yeni bir deneme gelene kadar bağımlı **yazmalar** gönderilmez, okumalar ve düşünme süreleri aynen
   oynatılır. Ret hata sayılmaz, özette ayrı satırdır ("iş kuralı reddi … bağımlı N yazma gönderilmedi").
   *İlk deneme uygun değildi:* reddedince turun kalanını tamamen atlamak hatayı sıfırladı ama yükü üçte bire düşürdü (100.800 → 31.202
   istek): ekipman alamayan çalışan uygulamadan çıkmaz. Yalnız bağımlı yazmaları atlayınca yük %95'te kaldı.
   *Durum koduyla ret (Diyalog, 5 Aralık 2026):* reddin yanıtında bakılacak alan yoksa uç `@durum` ile verilir
   (`/api/oturum>@503`): aynı anda açık oturum sınırı dolduğunda dönen 503 "yoğun" hata değil ret sayılır ve o oturumun soruları
   gönderilmez (önceden sorular 400 alıp hata oranını %10'a çıkarıyordu). Yalnız bilerek konmuş bir sınırın kodu yazılmalı; 503'ün
   tümünü ret saymak gerçek bir çöküşü gizler, bu yüzden uca bağlıdır.
   *Bağımsız ret ve yeni metin (Nabız, 17 Aralık 2026):* `/v1/durus>=409` da rettir ama sonraki yazmalar o kayda bağlı olmadığı için
   gönderilir. `yeni_metin` (`--yeni-metin aciklama`) metin alanına her istekte kısa ek koyar; aynı cümle yinelenince sunucu haklı olarak
   "zaten açık etiket var" diyordu.

2. **1000 sanal kullanıcı aynı kişiydi.** Kayıt tek çalışanla alınır (sicil 20042); tohumdaki 600 çalışan hiç kullanılmıyordu. Zimmet
   doğrulanmış PIN'i kişi başına önbellekte tuttuğu için scrypt neredeyse hiç çalışmıyor, ölçüm iyimser çıkıyordu. **`kisi`**
   (`--kisi sicil=20001-20600`, parçalara `--kisi-kaydir`): her sanal kullanıcı gövdedeki alana aralıktan kendi değerini koyar.

Yerelde 400 kullanıcı, temiz kurum verisi: önce hata %2,91 (2.936 × 409), sonra **%0**; istek 100.800 → 95.544; iş kuralı reddi 2.375
(teslim denemelerinin ~%29'u: kalabalık vardiya başında boş ekipman/belge); `teslim/on` p95 3 → **24 ms** (scrypt artık ölçülüyor:
gerileme değil, dürüst ölçüm).

> **Öğretici not:** Kayıttan oynatma yük testinde "hata oranı" iki şeyi karıştırabilir: sunucunun bozulması ve senaryonun gerçekte
> olamayacak bir şey yapması. İkincisini hata saymak alarm yorgunluğu yapar, susturmak da gerçek hatayı gizler. Doğrusu ayrı saymak.

### Yük altında kullanıcı gibi deneyen ajan (`yuk/ajan.py`, Aralık 2026)

Yük testi "ne kadar hızlı" sorusunu cevaplar, ajan ise "1000 kişi çalışırken gerçek bir kullanıcı ne yaşıyor" sorusunu.
Proje bilgisi gerektirmez: projenin `tests/yuk/senaryo.py` dosyasındaki `basla()` ile her rolle içeri girer, `ADIMLAR`'daki
ekranları gezer ve her ekranda aynı denemeleri yapar. İlk örneği Pusula'da (`pusula-is-takip`, `docs/AJAN.md`).

| Persona | Ne dener? | Bulgu |
|---|---|---|
| `gezgin` | her rolle her ekran | yakalanmamış JS hatası, 5xx (yüksek); konsol hatası, ekranda `undefined`/`NaN`/`Failed to fetch`/`Traceback` (orta) |
| `form` | ekrandaki metin kutusuna `<img onerror>`, 5000 karakter, emoji+Türkçe+RTL, yalnız boşluk; sonra ekranlar yeniden gezilir | kaydedilen HTML çalışırsa kritik (CSP açıkken, gerçek kullanıcı gibi) |
| `telefon` | 360 px + %125 yazı | yatay taşma, 32 px'ten küçük dokunma alanı (etiket ve görünmez `::after` kenarı sayılır) (düşük) |
| `baglanti` | ekran adımı sırasında tüm fetch/xhr düşürülür | ham metin (orta), hiç uyarı yok (düşük; düşen yollar, adımın hatası ve ekranın sonu yazılır); Türkçe uyarı geçer; çevrimdışı kuyruklu ekran bilgi; adım gezginde de takıldıysa ölçülemedi (bilgi) |
| `kotu_niyet` | gezintide görülen yazma istekleri bozuk JSON ve 2 MB gövdeyle | 5xx (yüksek); başka siteden (Origin) kabul bilgi |

- **Ne zaman:** iş akışı her gece hedef işinde, kullanıcılar gelip yük tepeye çıkınca (`YAYILMA` sn sonra) ajanı da başlatır (`AJAN=1`;
  elle çalıştırmada `ajan` kutusu). Sonuç: özetin sonunda "Kullanıcı gibi deneyen ajan" bölümü, `sonuc/ajan/rapor.json`,
  ekran görüntüleri `sonuc/ajan/kanit/`. Kritik/yüksek bulguda iş başarısız olmaz, `::warning` düşer; sabah kontrolü okur.
- **Hazırlık (isteğe bağlı):** senaryoda `hazirla(adres)` varsa yük başlamadan bir kez çağrılır (ör. demo alanı ayırmak), sonra `--bekle` sn beklenir.
- **Yerelde:** `python sablonlar/kurum-paketi/yuk/ajan.py --adres http://127.0.0.1:8080/ --senaryo ../zimmet/tests/yuk/senaryo.py --cikti tmp/ajan [--anahtar $YUK_TESTI_ANAHTARI]`
- **Yanlış alarm kuralları:** sabit süre değil koşul beklenir (senaryonun kendi beklemeleri, 30 sn üst sınır); aynı kök neden
  tek bulgu; tamamlanamayan adım bulgu değil bilgidir (yük altında zaman aşımı olabilir). Yalnız bir gece görülen bulgu sabah
  kontrolünde "yük kaynaklı olabilir" diye işaretlenir; iki gece üst üste görülürse gerçek sayılır.
- **İlk deneme (yerel, 4 Aralık 2026):** Kalkan ve Zimmet'te bağlantı kopunca ekranda "Sunucuya ulaşılamadı: Failed to fetch"
  (Pusula'da düzeltilen hatanın aynısı); Zimmet'te telefonda "Üzerimdekiler" (53 px) ve "Sayım" (12 px) yatay taşma.
  XSS, 5xx, bozuk JSON ve 2 MB gövde, başka siteden istek: iki projede de temiz.

```bash
# yerelde (Docker + Playwright gerekli)
HEDEF=zimmet KULLANICI=1000 KOMSU=0   bash sablonlar/kurum-paketi/yuk/ortak/calistir.sh
HEDEF=zimmet KULLANICI=1000 KOMSU=150 bash sablonlar/kurum-paketi/yuk/ortak/calistir.sh
```

## 7. İzleme

`/healthz` → `{"ok":true,"surum":"0.3.0","calismaSn":5321}`. Uptime Kuma (ya da kurumun izleme aracı) `ok` ile ayakta mı,
`surum` ile hangi sürüm kurulu, `calismaSn` küçülürse yeniden başladı mı görür. Sürüm GitHub'da zaten açıktır; ek bilgi sızmaz.
