# Site nasıl çalışıyor?

Bu doküman, siteyi kendi başına güncelleyebilmen ve "nasıl kurdun?" sorusuna cevap verebilmen için.

## Büyük resim

1. Kod GitHub'da durur (`ysfdurak/ysfdurak.com`).
2. `main` dalına bir değişiklik gönderilince Cloudflare bunu fark eder, `npm run build` çalıştırır.
3. Astro tüm sayfaları düz HTML dosyalarına çevirir ve `dist/` klasörüne yazar.
4. Cloudflare Workers bu klasörü dünyadaki sunucularından yayınlar (`wrangler.jsonc` bunu tarif eder).

Sunucu, veritabanı veya giriş yok. Bu yüzden ücretsiz, hızlı ve bakım gerektirmiyor. Google sayfaları düz HTML olarak okuduğu için SEO açısından da en iyi durum bu.

## Dosyalar

| Dosya / klasör | Ne işe yarar |
| --- | --- |
| `src/data/site.ts` | İsim, e-posta, GitHub/LinkedIn, ana başlık ve açıklama |
| `src/data/projects.ts` | **Tüm projeler.** Yeni proje = bu listeye bir kayıt. Sayfası otomatik oluşur. |
| `src/data/rota.json` | **Rota sayfası** (`/tr/rota/`, `/en/roadmap/`): projelerin güncel durumu. "Durumları güncelle" becerisi yalnız bu dosyayı değiştirir. |
| `src/i18n/ui.ts` | Menü ve buton metinleri (TR/EN) |
| `src/layouts/Base.astro` | Her sayfanın ortak iskeleti; SEO etiketleri burada |
| `src/components/` | Sayfa şablonları (ana sayfa, proje sayfası, kart vb.) |
| `src/pages/` | Adresler. Dosya yolu = URL (ör. `pages/tr/hakkimda.astro` → `/tr/hakkimda/`) |
| `src/styles/global.css` | Renkler ve tasarım |
| `public/` | Olduğu gibi kopyalanan dosyalar: `robots.txt`, `_redirects`, favicon |

## Sık yapılacak işler

- **Proje eklemek:** `projects.ts` içine bir kayıt ekle (`slug`, `name`, `category`, `hosting`, TR ve EN metinleri). Canlı adresi olunca `url` alanını doldur; "Dene" butonu kendiliğinden açılır.
- **İngilizce görseller:** Uygulama İngilizce de açılıyorsa ekran görüntülerine `srcEn`, kayda `ogEn` ekle; EN sayfada bunlar gösterilir.
- **Uygulama iki dilliyse:** Kayda `langParam: true` ekle; “Dene” bağlantısı sayfanın diline göre `?lang=tr` veya `?lang=en` ile açılır.
- **Tasarım kararları:** Kayda `decisions: { tr: [...], en: [...] }` eklenirse sayfada “Tasarım kararları ve nedenleri” bölümü çıkar (Aday Atölyesi).
- **Tanıtım videosu:** `video: { src, poster, w, h, lang, caption }`. Dosyalar `public/video/` altında; `lang: 'en'` verilirse yalnız İngilizce sayfada görünür. Altyazı videonun içine işlenmiştir.
- **Yalnız Türkçe uygulama:** Kayda `turkishOnly: { en: '...' }` ekle; İngilizce sayfada “For Turkish speakers” etiketi ve bu açıklama çıkar (Kesit, İngilizce Atölyesi, Aday Atölyesi). Bu uygulamalarda `langParam: true` da var: “Dene” bağlantısı `?lang=en` ile uygulamanın İngilizce tanıtım turunu açar; arayüz yine Türkçedir.
- **Windows indirme düğmesi:** Masaüstü sürümü olan projede kayda `download` alanını ekle (ör. GitHub'daki `releases/latest` adresi); proje sayfasında “Windows için indir” düğmesi çıkar.
- **Vaka sayfası:** Kayda `caseStudy: { tr: {...}, en: {...} }` eklenir. Alanlar: `results` (ölçülebilir sonuçlar, kutucuk olarak görünür), `feedback` (gerçek geri bildirim → yapılan değişiklik; `who` ve `when` isteğe bağlı), `role` (rolüm ve yapım süreci), `lessons` (öğrendiklerim). Boş bırakılan bölüm sayfada görünmez.
- **Kesinti izleme:** Sunucuda sağlık adresi olan projeye `health: '/healthz'` eklenir. Ayrıntı: `docs/IZLEME.md`.
- **Rehber yazısı eklemek:** `src/pages/tr/rehber/` altına yeni bir `.md` dosyası. Üstteki ön bilgi alanları: `title`, `description`, `updated`, isteğe bağlı `image` ve `tool` (ilgili uygulama kutusu). Liste sayfası, site haritası ve "Article" yapılandırılmış verisi kendiliğinden oluşur. Yazıyı ilgili projeye bağlamak için proje kaydına `guides` eklenir.
- **Rota (durum listesi):** `src/data/rota.json` içinde her proje için `durum` (`canli`, `pilot`, `gelistiriliyor`, `beklemede`, `fikir`), `yayinda` (false ise sayfada görünmez), TR/EN `durum_notu` ve `son_guncelleme` durur. `proje` alanı `projects.ts`'teki slug ise ad proje sayfasına bağlanır. `ozel_not` hiçbir yerde gösterilmez. Hatalı kayıt derlemeyi durdurur, yani bozuk veri yayına çıkmaz.
- **Gece modu:** Renklerin açık ve koyu değerleri `global.css`'in başında. Koyu değerler iki blokta durur (cihaz ayarı + elle seçim); birini değiştirirsen ötekini de değiştir. Menüdeki düğme Cihaza göre → Koyu → Açık sırasıyla döner, seçim tarayıcıda (`localStorage` → `tema`) saklanır. Alt alan adlarındaki uygulamalar bu seçimi görmez, kendi ayarlarını izler.
- **RSS ve Yenilikler:** `/tr/rss.xml`, `/en/rss.xml` ve okunur hâli `/tr/yenilikler/`, `/en/updates/`. Elle bakım yok: `src/data/rss.ts` her derlemede `rota.json` kayıtlarından ve Rehber yazılarından üretir. Rota kaydının tarihi ya da durumu değişince okuyucuya yeni haber olarak düşer; değişmeyen kayıt tekrar düşmez. RSS bilerek geri planda: görünen yerlerde yalnız "Yenilikler" yazar, akış adresi sayfanın en altında ve `<head>` etiketinde durur. Akış asıl olarak ileride LinkedIn'e otomatik paylaşım ya da RSS'ten e-posta gibi otomasyonlara kaynak olsun diye var.
- **Logo:** Tam logo (okçu, turuncu Y, yay = D, "Sahadan karara") `public/img/logo/logo-tam-acik|koyu.webp|png`; kaynağı kullanıcının kendi tasarımı, arka planı şeffaflaştırılıp koyu tema için siyahlar beyaza çevrildi. Menüde logonun yatay hâli `public/img/logo/logo-yatay-acik|koyu.webp` (okçu amblemi + logodaki harflerle YUSUF DURAK / SAHADAN KARARA). İngilizce sayfalar `-en-` sürümlerini kullanır (FROM THE FIELD / TO DECISIONS); logodaki yazı tipine en yakın açık font Squada One ile dizildi (OFL), sekme simgesi `public/favicon.svg`. Paylaşım görselleri (`public/img/og/site-*.jpg`) tam logoyu kullanır.
- **Tasarım dili (30 Kasım 2026):** Renkler, yazı tipi (Plus Jakarta Sans, siteden sunulur; dışarıya istek yok) ve ölçüler `global.css`'in başındaki değişkenlerde. Dört küme rengi `--k-teal/blue/purple/amber`; bir öğeye `data-renk="teal"` verilince içinde `var(--k)` o renk olur.
- **Çözüm kümeleri:** Ad ve sıra `projects.ts → CATEGORIES`, numara/renk/açıklama `src/data/kumeler.ts`. Ana sayfadaki "X canlı · +Y rota" sayıları derlemede hesaplanır.
- **Rota'da küme:** Proje sayfası olan kayıt kümesini projeden alır. Proje sayfası OLMAYAN her kayıtta `"kume"` alanı zorunlu (`operasyon | veri | ekip | ogrenme`); yoksa derleme durur. "Durumları güncelle" yeni kayıt eklerken bunu da yazmalı.
- **Rehber kümeleri:** `src/data/rehber.ts`. Yeni bir rehber `.md` eklenince `REHBER_ESLEME`'ye dosya adı, küme ve kısa etiket de eklenmeli; yoksa derleme hangi dosyanın eksik olduğunu söyleyerek durur. Okuma süresi kelime sayısından hesaplanır.
- **Site içi arama:** Üst menüdeki "Ara" (kısayol `/` ya da Ctrl+K) ilk açılışta `/tr/ara.json` ya da `/en/ara.json`'u indirir; dizin `src/data/ara.ts`'te projeler, Rota ve Rehber'den üretilir. Elle bakım yok.
- **Kök adres ve dil:** `ysfdurak.com/` adresini `worker/kok.js` karşılar: tarayıcı dili Türkçeyse `/tr/`, başka bir dilse `/en/`, dil bilgisi yoksa (Googlebot) `/tr/`. Worker yalnız kök adreste çalışır (`wrangler.jsonc` → `run_worker_first`); diğer bütün sayfalar doğrudan statik dosyadır.
- **Paylaşım görseli:** Kendi görseli olmayan sayfalar (ana sayfa, Projeler, Hakkımda, Rota...) `public/img/og/site-tr.jpg` / `site-en.jpg` kullanır. Görsel, öne çıkan üç projenin kart görüntüsünden üretilmiştir; öne çıkanlar değişirse yeniden üretilmeli. Proje ve Rehber sayfalarının kendi görseli vardır.
- **Rehber başlıkları:** Rehber yazılarında sekme başlığına " | Yusuf Durak" eklenmez (`Guide.astro` → `titleSuffix={false}`); uzun başlık arama sonucunda kesilmesin diye.
- **Vitrine almak:** Kayda `featured: true` ekle.
- **Metin değiştirmek:** İlgili dosyayı GitHub'da açıp kalem simgesiyle düzenleyebilirsin; kaydedince site birkaç dakikada güncellenir.

## SEO'da ne yapıldı

- Her sayfanın kendi `title`, `description` ve `canonical` etiketi var.
- TR ve EN sayfaları `hreflang` ile birbirine bağlı; Google doğru dili doğru kişiye gösterir.
- `sitemap-index.xml` her derlemede otomatik üretilir.
- Ana sayfada `Person`, proje sayfalarında `SoftwareApplication` yapılandırılmış verisi var.
- `robots.txt` siteyi açar, ileride gelecek `/app/` demo ekranlarını kapatır.

## Analitik

Cloudflare Web Analytics, Cloudflare panelinden açılır ve koda bir şey eklemeden çalışır (çerezsiz).
