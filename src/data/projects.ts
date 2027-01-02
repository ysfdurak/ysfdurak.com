// Tüm projeler bu tek listede durur. Yeni proje eklemek = bu listeye bir kayıt eklemek.
// Proje sayfaları (/tr/projeler/<slug>/ ve /en/projects/<slug>/) otomatik üretilir.

import { PROJE_SAYILARI } from './proje-sayilari.mjs'; // üretilir: projelerin kendi sayilar.json dosyalarından
import { sayiEn, sayiTr } from './sayi-yaz.ts';
import { testSayisi } from './guvence.ts'; // uzantı: bu dosya düz node ile de okunur (scripts/*.mjs)

export type Lang = 'tr' | 'en';
export type Category = 'operasyon' | 'ekip' | 'veri' | 'ogrenme' | 'yan';
export type Hosting = 'static' | 'vps' | 'desktop' | 'windows' | 'repo' | 'external';

export interface ProjectText {
  tagline: string; // tek cümle: kime, hangi problem
  problem: string; // sahada ne oluyordu
  solution: string[]; // temel kararlar / özellikler
}

/** Vaka sayfası: projenin sahadaki karşılığı. Her alan isteğe bağlı; boş olan bölüm sayfada görünmez. */
export interface CaseStudy {
  /** Benim rolüm ve yapım süreci: problemi kim tanımladı, kararları kim verdi, yapay zekâ neyi yaptı. */
  role?: string;
  /** Ölçülebilir sonuçlar (ör. { value: '5 dk', label: 'aylık rapor süresi (önce 2-3 saat)' }). */
  results?: { value: string; label: string }[];
  /** Gerçek geri bildirim → yapılan değişiklik. who: kim (ör. "Depo vardiya amiri"), when: "Kasım 2026". */
  feedback?: { said: string; done: string; who?: string; when?: string }[];
  /** Öğrendiklerim / bir dahakine farklı yapacaklarım. */
  lessons?: string[];
}

export interface Shot {
  src: string;
  /** İngilizce arayüzle çekilmiş görüntü (EN sayfada gösterilir). Yoksa src kullanılır. */
  srcEn?: string;
  /** İngilizce sayfada gösterilmez (uygun İngilizce görüntü yoksa). */
  trOnly?: boolean;
  w: number;
  h: number;
  alt: { tr: string; en: string };
}

export interface Project {
  slug: string;
  name: string;
  /** İngilizce sayfada gösterilen ad (marka adı aynı kalır, açıklayıcı kısım çevrilir). Yoksa name kullanılır. */
  nameEn?: string;
  category: Category;
  featured?: boolean;
  hosting: Hosting;
  /** Ziyaretçinin girdiği ortam: ortak demo, kişisel deneme alanı, kişisel oturum ya da yalnız cihazda çalışan araç. */
  env: Env;
  /** Canlı uygulama adresi. Boşsa "Dene" butonu "Canlı sürüm yakında" yazar. */
  url?: string;
  /** "Dene" düğmesinin gideceği girişsiz deneme adresi (ör. tarayıcı demosu). Verilirse url ikinci düğme olur
   *  ("Sunucu sürümü"); hesapla giriş gerektiren canlı sürümün önüne girişsiz yol koymak için. */
  tryUrl?: string;
  /** İngilizce sayfada "Dene" düğmesinin gideceği ayrı canlı adres (ör. İngilizce örnek verili demo). Yoksa url kullanılır. */
  urlEn?: string;
  repo?: string;
  /** Birden çok depo varsa (ör. Kesit paketi): her biri ayrı "Kaynak kod · <ad>" düğmesi olur. */
  repos?: { label: string; labelEn?: string; url: string }[];
  /** Paketteki her uygulamanın canlı adresi (ör. Kesit): her biri ayrı "Uygulama · <ad>" düğmesi olur.
   *  Arama motoru bu uygulamaları ana siteden giden bağlantılarla bulur (yalnız depo bağlantısı yetmez). */
  apps?: { label: string; labelEn?: string; url: string }[];
  tech: string[];
  tr: ProjectText;
  en: ProjectText;
  /** Ekran görüntüleri (public/ altında). İlki sayfanın en üstünde büyük gösterilir. */
  shots?: Shot[];
  /** Paylaşım önizlemesi (1200x630). LinkedIn/WhatsApp'ta görünür. */
  og?: string;
  /** İngilizce paylaşım görseli (EN sayfada). Yoksa og kullanılır. */
  ogEn?: string;
  /** Projenin MCP adresi varsa "Claude'a bağla" bölümü gösterilir. */
  mcp?: {
    url: string;
    tools: number;
    /** Kutunun giriş cümlesi; projeye özgü (başka projenin adı geçmesin). */
    lead: { tr: string; en: string };
    /** Bağlanma adımları, | ile ayrılır; giriş/izin adımı projeye göre. */
    steps: { tr: string; en: string };
    prompts: { tr: string[]; en: string[] };
    /** false: shots[1] MCP kutusunda gösterilmez (Claude içi görüntü yoksa), galeride kalır. */ gorsel?: boolean };
  /** Ziyaretçi demosu varsa kısa açıklaması. */
  demo?: { tr: string; en: string };
  /** İndirilebilir masaüstü sürümü varsa "Windows için indir" düğmesi gösterilir. */
  download?: string;
  /** Uygulama TR/EN destekliyorsa "Dene" bağlantısına sayfanın dili ?lang=tr|en olarak eklenir. */
  langParam?: boolean;
  /** Uygulama yalnızca Türkçe konuşanlar için (arayüz ve içerik Türkçe). EN sayfada etiket ve bu açıklama gösterilir. */
  turkishOnly?: { en: string };
  /** Sunucudaki sağlık adresi (ör. '/healthz'). Kesinti izleme bu adresi de kontrol eder. */
  health?: string;
  /** Kesinti izleme: canlı sayfanın <title> etiketinde aranacak metin (ör. 'Pusula'). Yanlış sayfaya
   *  yönlendirme ya da boş/hata sayfası 200 dönse bile yakalanır. url'i olan her projede zorunlu
   *  (PR kontrolü eksikse uyarır). */
  isaret?: string;
  /** Bu projeyle ilgili rehber yazıları (yalnız Türkçe sayfada gösterilir). */
  guides?: { title: string; url: string }[];
  /** Vaka sayfası bölümleri (rol, sonuçlar, geri bildirim → değişiklik, öğrendiklerim). */
  caseStudy?: { tr: CaseStudy; en: CaseStudy };
  /** Tasarım kararları ve nedenleri (sayfada ayrı bölüm). */
  decisions?: { tr: string[]; en: string[] };
  /** Kısa tanıtım videosu (altyazısı videoya işlenmiş). `lang` verilirse yalnız o dildeki sayfada gösterilir.
   *  srcEn/posterEn: İngilizce sayfada gösterilen İngilizce sürüm. loop: sayfanın üstünde ilk ekran görüntüsünün
   *  yerine kendiliğinden, sessiz ve döngüyle oynayan kısa video (hareket azaltma tercihinde oynamaz). */
  video?: {
    src: string;
    poster: string;
    srcEn?: string;
    posterEn?: string;
    w: number;
    h: number;
    lang?: Lang;
    caption: { tr: string; en: string };
    loop?: { src: string; poster: string; srcEn?: string; posterEn?: string; w: number; h: number; alt: { tr: string; en: string } };
  };
  /** Yöntem ve gizlilik sayfası (varsa demo bölümünde bağlantı gösterilir). */
  method?: { tr: string; en: string };
  /** Kuruma hazır: sayfada "Kurumunuzda kurun" bölümü ve rozet (docs/KURUMA_HAZIR.md).
   *  rehber: kurulum rehberi (KURULUM.md), paketler: GitHub Releases, yollar: kurulum seçenekleri (kısa). */
  kurulum?: { rehber: string; paketler: string; yollar: { tr: string[]; en: string[] } };
}

export const CATEGORIES: Record<Category, { tr: string; en: string; trSlug: string; enSlug: string }> = {
  // Sıra sitede numaralı gösterilir (01 Operasyon, 02 Veri, 03 İş ve Ekip, 04 Öğrenme); renkler src/data/kumeler.ts'te.
  // 05 Yan projeler (15 Aralık 2026 kararı): yalnız Projeler sayfasının sonunda; ana sayfa, Hakkımda ve alt bilgideki
  // dört ana küme listesine girmez (KUMELER yalnız dördünü taşır, YAN_KUME ayrı).
  operasyon: { tr: 'Operasyon ve Depo', en: 'Operations and Warehouse', trSlug: 'operasyon', enSlug: 'operations' },
  veri: { tr: 'Veri ve Raporlama', en: 'Data and Reporting', trSlug: 'veri', enSlug: 'data' },
  ekip: { tr: 'İş ve Ekip', en: 'Work and Teams', trSlug: 'is-ve-ekip', enSlug: 'work-and-teams' },
  ogrenme: { tr: 'Öğrenme', en: 'Learning', trSlug: 'ogrenme', enSlug: 'learning' },
  yan: { tr: 'Yan projeler', en: 'Side projects', trSlug: 'yan-projeler', enSlug: 'side-projects' },
};

export type Env = 'shared' | 'personal' | 'session' | 'device' | 'pc';
/** Kartta tek satır: ziyaretçi ne tür bir ortama giriyor, verisi nerede duruyor. */
export const ENV_LABEL: Record<Env, { tr: string; en: string }> = {
  shared: { tr: 'Ortak demo: örnek veri, diğer ziyaretçiler de görür', en: 'Shared demo: sample data that other visitors also see' },
  personal: { tr: 'Kişisel deneme alanı: yalnız sana açılır, süre sonunda silinir', en: 'Personal trial space: only yours, deleted after a set time' },
  session: { tr: 'Kişisel oturum: kaydedilmez, sorular yapay zekâya gider', en: 'Personal session: not saved; questions go to an AI service' },
  device: { tr: 'Yalnız cihazında çalışır: veri tarayıcından çıkmaz', en: 'Runs only on your device: data stays in your browser' },
  pc: { tr: 'Bilgisayarına kurulur: veri bilgisayarından çıkmaz', en: 'Installed on your PC: data stays on your computer' },
};

/** Kartta gösterilen kısa hâli; uzun cümle (ENV_LABEL) kartın title'ında ve proje sayfasında durur. */
export const ENV_SHORT: Record<Env, { tr: string; en: string; icon: string }> = {
  shared: { tr: 'Ortak demo', en: 'Shared demo', icon: '👥' },
  personal: { tr: 'Kişisel deneme alanı', en: 'Personal trial space', icon: '⏳' },
  session: { tr: 'Yapay zekâ kullanır', en: 'Uses an AI service', icon: '🤖' },
  device: { tr: 'Veri cihazında kalır', en: 'Data stays on your device', icon: '🔒' },
  pc: { tr: 'Bilgisayarına kurulur', en: 'Installs on your PC', icon: '💻' },
};

/** Projeler sayfasındaki "nerede çalışır" filtresi. Bir proje birden çok gruba girebilir. */
export const PLATFORM: Record<Hosting, ('tarayici' | 'sunucu' | 'windows')[]> = {
  static: ['tarayici'],
  vps: ['sunucu'],
  desktop: ['tarayici', 'windows'],
  windows: ['windows'],
  repo: [],
  external: ['tarayici'],
};

export const HOSTING_LABEL: Record<Hosting, { tr: string; en: string }> = {
  static: { tr: 'Tarayıcıda çalışır', en: 'Runs in the browser' },
  vps: { tr: 'Sunucuda çalışır', en: 'Runs on a server' },
  desktop: { tr: 'Tarayıcı + Windows masaüstü', en: 'Browser + Windows desktop' },
  windows: { tr: 'Windows masaüstü', en: 'Windows desktop' },
  repo: { tr: 'Kaynak kod ve vaka', en: 'Source code and case study' },
  external: { tr: 'Ayrı sitede', en: 'Separate site' },
};

const GH = 'https://github.com/ysfdurak/';

/** Apache-2.0 ile açık kaynak olan depolar (geliştirici ve veri araçları, Aralık 2026 kararı). Diğerleri PolyForm Shield 1.0.0. */
export const APACHE_DEPOLAR = ['sorgu-haritasi', 'measure-sieve', 'kiyas', 'sirdas', 'sentetik-veri-atolyesi', 'termin-olasiligi'];

/** Projenin deposu Apache-2.0 mı? (tek depolu ve çok depolu projeler) */
export function apacheMi(p: Project): boolean {
  const adresler = [p.repo, ...(p.repos ?? []).map((r) => r.url)].filter(Boolean) as string[];
  return adresler.length > 0 && adresler.every((u) => APACHE_DEPOLAR.some((d) => u.replace(/\/+$/, '').endsWith('/' + d)));
}

// Sitede yalnızca tamamlanmış ve yayına hazır projeler durur.
// Pilotu süren ya da üzerinde çalışılan projeler (WDL, Sorter Studio, ShiftFlow, Mal Kabul,
// Toplama Rotası, İşbaşı, Pit Duvarı, Bütçe Sapma, Ölçü Eleği (Measure Sieve olarak 25 Kasım'da geri döndü), Otopano, Örtü (Sırdaş olarak 18 Kasım'da geri döndü), Sunum Atölyesi,
// Ünite Atölyesi, Kıvılcım) 12 Kasım 2026'da çıkarıldı; eski metinleri 847188b commit'inde duruyor.
export const PROJECTS: Project[] = [
  // ── Operasyon ve depo ────────────────────────────────────────────
  {
    slug: 'video-zaman-etudu',
    kurulum: {
      rehber: GH + 'video-zaman-etudu/blob/main/KURULUM.md',
      paketler: GH + 'video-zaman-etudu/releases',
      yollar: {
        tr: ['Windows: sessiz kurulum, Intune / SCCM / GPO ile dağıtım', 'Veri bilgisayarda kalır', 'Paket SHA256 ile doğrulanır'],
        en: ['Windows: silent install, deploy with Intune / SCCM / GPO', 'Data stays on the PC', 'Package verified with SHA256'],
      },
    },
    caseStudy: {
      tr: { role: "Şirkette kullanmak için başladım: kronometreyle yapılan etütte kaçan anı tekrar izleyememek ve sonuçları elle Excel’e geçirmek asıl sorundu. Windows ve tarayıcı olmak üzere iki sürüm, videonun bilgisayardan hiç çıkmaması ve ticari olmaması benim kararlarım; kod yapay zekâ (Claude) ile yazıldı. Kullanırken yetersiz bulduğum yerleri kullanıcı gözüyle inceletip bulguları sırayla düzelttirdim." },
      en: { role: "I started it for use at my company: in stopwatch studies a missed moment cannot be replayed and results are copied into Excel by hand. The two versions (Windows and browser), keeping the video on the computer and keeping it non-commercial are my decisions; the code was written with AI (Claude). Where I found it lacking in use, I had it reviewed from a user’s point of view and the findings fixed one by one." },
    },
    method: { tr: '/tr/projeler/video-zaman-etudu/yontem-ve-gizlilik/', en: '/en/projects/video-zaman-etudu/method-and-privacy/' },
    name: 'Video İş Etüdü',
    nameEn: 'Video Work Study',
    category: 'operasyon',
    featured: true,
    hosting: 'desktop',
    env: 'device',
    url: 'https://zaman-etudu.ysfdurak.com/',
    isaret: 'İş Etüdü',
    langParam: true,
    repo: GH + 'video-zaman-etudu',
    download: GH + 'video-zaman-etudu/releases/latest',
    guides: [
      { title: 'Zaman etüdü nasıl yapılır? Standart süre hesaplama (örnekli)', url: '/tr/rehber/zaman-etudu-nasil-yapilir/' },
      { title: 'Takt zamanı nedir, nasıl hesaplanır?', url: '/tr/rehber/takt-zamani-nedir/' },
      { title: 'İş örneklemesi nedir? Gözlem sayısı ve güven aralığı', url: '/tr/rehber/is-orneklemesi-nedir/' },
      { title: 'Hat dengeleme nedir? Yamazumi grafiği ve denge verimi', url: '/tr/rehber/hat-dengeleme-yamazumi/' },
      { title: 'Standart iş kombinasyon tablosu nedir?', url: '/tr/rehber/standart-is-kombinasyon-tablosu/' },
      { title: '7 israf nedir? İsraf çeşitleri ve örnekleri', url: '/tr/rehber/7-israf-nedir/' },
      { title: 'Zaman etüdü için video çekimi ve çalışan bilgilendirme şablonu', url: '/tr/rehber/zaman-etudu-video-cekimi-calisan-bilgilendirme/' },
    ],
    tech: ['JavaScript', 'IndexedDB', 'C#', 'WPF', '.NET 10', 'SQLite', 'Excel (OpenXML)', 'Cloudflare Workers', 'GitHub Actions'],
    shots: [
      { src: '/img/video-zaman-etudu/olcum.webp', srcEn: '/img/video-zaman-etudu/olcum-en.webp', w: 1440, h: 900, alt: { tr: 'Ölçüm: gerçek bir kargo ayrıştırma videosunda adım adım zamanlama; kaç çevrim ölçüldüğü ve kaç önerildiği yanında yazar', en: 'Measure: step-by-step timing on real parcel-sorting footage, with the cycles measured and recommended next to it' } },
      { src: '/img/video-zaman-etudu/analiz.webp', srcEn: '/img/video-zaman-etudu/analiz-en.webp', w: 1440, h: 900, alt: { tr: 'Analiz: 5 çevrimde standart süre 4,955 sn (ön sonuç), takt 4 sn ile doluluk %124, gereken gözlem sayısı ve çevrim değişkenliği', en: 'Analysis: over 5 cycles the standard time is 4.955 s (preliminary), 124% of a 4 s takt, with required observations and cycle variation' } },
      { src: '/img/video-zaman-etudu/yamazumi.webp', srcEn: '/img/video-zaman-etudu/yamazumi-en.webp', w: 1440, h: 900, alt: { tr: 'Hat dengeleme (Yamazumi): tek operatörün yükü taktı bekleme yüzünden aşıyor', en: 'Line balancing (Yamazumi): the single operator overruns takt because of waiting' } },
      { src: '/img/video-zaman-etudu/adim-kartlari.webp', srcEn: '/img/video-zaman-etudu/adim-kartlari-en.webp', w: 1440, h: 900, alt: { tr: 'Adım kartları: videodan seçilmiş kare, bitiş anı, israf türü ve iyileştirme fikri', en: 'Step cards: a frame from the video, end point, waste type and improvement idea' } },
      { src: '/img/video-zaman-etudu/is-orneklemesi.webp', srcEn: '/img/video-zaman-etudu/is-orneklemesi-en.webp', w: 1440, h: 900, alt: { tr: 'İş örneklemesi: tekstil kontrol masasında 40 rastgele gözlem, kategori payları ve güven aralıkları', en: 'Work sampling: 40 random observations at a textile inspection table with shares and confidence intervals' } },
      { src: '/img/video-zaman-etudu/calismalar.webp', srcEn: '/img/video-zaman-etudu/calismalar-en.webp', w: 1440, h: 900, alt: { tr: 'Etütler: yöntem seçimi (zaman etüdü, iş örneklemesi, hat dengeleme, önce / sonra) ve gerçek videolarla yapılmış etütler', en: 'Studies: choosing the method (time study, work sampling, line balancing, before / after) and the studies made on real footage' } },
    ],
    og: '/img/video-zaman-etudu/og.jpg',
    ogEn: '/img/video-zaman-etudu/og-en.jpg',
    video: {
      src: '/video/zaman-etudu-tanitim-tr.mp4',
      poster: '/video/zaman-etudu-tanitim-tr.webp',
      srcEn: '/video/zaman-etudu-promo-en.mp4',
      posterEn: '/video/zaman-etudu-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '34 saniyede Video İş Etüdü: önce sorunuza uyan yöntem seçiliyor, sonra gerçek bir kargo ayrıştırma kaydında 5 çevrim ölçülüyor; standart süre, takt uyumu, Yamazumi, standart iş tablosu, israf ve adım kartları programda çıkıyor. Tekstil kontrol masasındaki 40 gözlemlik iş örneklemesi de gerçek ölçüm.',
        en: 'Video Work Study in 34 seconds: pick the method that fits your question, then 5 cycles are timed on real parcel-sorting footage; standard time, takt fit, Yamazumi, standard work, waste and step cards come out of the app. The 40-observation work sampling at a textile inspection table is a real measurement too.',
      },
      loop: {
        src: '/video/zaman-etudu-dongu-tr.mp4',
        poster: '/video/zaman-etudu-dongu-tr.webp',
        srcEn: '/video/zaman-etudu-loop-en.mp4',
        posterEn: '/video/zaman-etudu-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Video İş Etüdü kısa döngü: yöntem seçimi, gerçek depo videosunda ölçüm, standart süre özeti ve çevrim grafiği, adım kartları',
          en: 'Video Work Study short loop: choosing the method, timing on real warehouse video, the standard-time summary and cycle chart, step cards',
        },
      },
    },
    demo: {
      tr: 'Hesap ve kurulum gerekmez. Uygulamayı açıp “Demo etüdü aç” bağlantısına tıklayın: bir tekstil fabrikasında paket etiketleme işinin gerçek videosu ve hazır ölçümleri yüklenir, analiz ekranında sonuçlar görünür. Kendi işinizde önce yöntemi seçersiniz; her kart hangi soruyu cevapladığını söyler. Kendi videonuzla yeni etüt de başlatabilirsiniz; etütler yalnızca tarayıcınızda saklanır, video hiçbir sunucuya yüklenmez. Windows sürümü de Türkçe ve İngilizce; aynı etüt paketini (.vzetud) ve toplu yedeği açar.',
      en: 'No account or install needed. The app opens in English from this page: click “Open demo study” and a real video of bag labelling in a textile factory loads with ready measurements; the analysis screen shows the results. For your own job you first pick the method; each card says which question it answers. You can also start a study with your own video; studies stay in your browser and the video is never uploaded. The Windows version is also in English and Turkish and opens the same study packages (.vzetud) and backups.',
    },
    tr: {
      tagline: 'Videodan iş adımlarını ölçen, standart süreyi hesaplayan ve Excel’e aktaran zaman etüdü aracı. Tarayıcıda ve Windows’ta çalışır.',
      problem:
        'Kronometreyle yapılan zaman etüdünde kaçan bir an tekrar izlenemez; paralel işler ve beklemeler ayrıştırılamaz, kaç gözlemin yeterli olduğu çoğu zaman tahminle söylenir. Sonuçlar elle Excel’e geçirilirken hata da eklenir.',
      solution: [
        'Ölçüm video zamanından alınır: Başla → Ölç → Ölç. Duraklatma ve yavaş oynatma süreyi bozmaz; adım sınırı kare kare ince konumlamayla bulunur',
        'Yöntem kartla seçilir: zaman etüdü (kaç saniye sürmeli?), iş örneklemesi (zaman nereye gidiyor?), hat dengeleme, önce / sonra. Adımlar VA / SVA / NVA olarak sınıflanır',
        'Araya giren bekleme “kayıp” işaretlenir: standart süreye girmez ama NVA payında görünür. Ölçüm hatası ise hiç sayılmaz',
        'Student-t ile adım bazında gözlem yeterliliği (varsayılan %95 güven, ±%5 hata) ve işin süresine göre önerilen çevrim sayısı (General Electric tablosu); yeterli ölçüm yoksa sonuç “Ön sonuç” diye işaretlenir',
        'Tempo ve tolerans ayrı adımdır: siz onaylayana kadar sonuç “standart süre” diye gösterilmez. Tolerans oranını bilmeyene birkaç soruyla ILO paylarından öneri çıkar; makine adımına operatörün temposu uygulanmaz',
        'Akışlı ölçüm: Başla videoyu da oynatır, düğmede biten adımın adı yazar, sıradaki adım ve çevrim kendiliğinden gelir; Ctrl+Z son kaydı geri alır, etüt kaldığı yerden açılır',
        'Bir etütte 20 videoya kadar: farklı operatör ve vardiyaların çevrimleri tek sonuçta birleşir, videolar arası fark ayrıca görünür; kart sonucun kaç operatörü kapsadığını söyler',
        'Dağılım grafiği ve aykırı kayıt tespiti (IQR); aykırılar silinmeden ölçüm hatası olarak ayrılır. Takt süresine göre doluluk ve gereken operatör sayısı',
        'Yalın araçlar: hat dengeleme (Yamazumi) ve takta göre otomatik dağıtım, standart iş kombinasyon tablosu, 7 israfa göre iyileştirme fikirleri, video kareli adım kartları (görsel iş talimatı)',
        'İş örneklemesi: videoda rastgele anlarda gözlem, kategori payları, güven aralığı ve hedef hata için gereken gözlem sayısı',
        'Önce / sonra karşılaştırması ve iki videoyu yan yana, adım adım izleme',
        'Özet sayfalı Excel raporu, yazdır / PDF ve etüdü başka bilgisayara taşıyan .vzetud paketi; bütün etütler tek .zip ile yedeklenir. Video ve klasör yolu paylaşılmaz',
        'İşin sırasını izleyen beş sekme: Etütler → Tanım → Ölçüm → Analiz → İyileştirme. Yalın araçlar ve ileri ayarlar istenince açılır; seçilmezse ekranlar sade kalır. Adım listesi başka etütten alınır, kayıtlar toplu düzeltilir, etüt onaylanır; ilk açılışta kısa tur yol gösterir',
        'İki sürüm, tek kural seti: sunucusuz tarayıcı sürümü ve Windows masaüstü, ikisi de Türkçe ve İngilizce. Ortak test dosyaları (61 hesap örneği, 86 paket senaryosu ve ileri analizler) her gönderimde iki sürümün aynı sonucu ve aynı paketi ürettiğini doğrular',
      ],
    },
    en: {
      tagline: 'A time-study tool that measures work steps from video, calculates standard time and exports to Excel. Runs in the browser and on Windows.',
      problem:
        'In stopwatch time studies a missed moment cannot be replayed, parallel work and waiting cannot be separated, and whether there are enough observations is usually a guess. Copying results into Excel by hand adds errors.',
      solution: [
        'Times come from the video position: Start → Measure → Measure. Pausing and slow playback do not distort durations; step boundaries are found with frame-level nudging',
        'The method is picked from cards: time study (how many seconds should it take?), work sampling (where does the time go?), line balancing, before / after. Steps are classified VA / SVA / NVA',
        'An interruption is marked as lost time: it stays out of the standard time but shows in the NVA share. A measuring error is not counted at all',
        'Per-step sample sufficiency with Student-t (default 95% confidence, ±5% error) and recommended cycles for the job’s duration (General Electric table); without enough timings the result is marked “Preliminary”',
        'Pace and allowance are a separate step: until you confirm them the result is not called “standard time”. If you do not know the allowance, a few questions suggest one from the ILO figures; the operator’s pace is not applied to machine steps',
        'Guided measuring: Start also plays the video, the button names the step that is ending, and the next step and cycle come up on their own; Ctrl+Z undoes the last record and a study reopens where you left off',
        'Up to 20 videos in one study: cycles from different operators and shifts combine into one result, the difference between videos is shown, and a card states how many operators the result covers',
        'Distribution chart and outlier detection (IQR); outliers are set aside as measuring errors without being deleted. Load and required operators against takt time',
        'Lean tools: line balancing (Yamazumi) with automatic distribution by takt, standard work combination sheet, improvement ideas by the 7 wastes, step cards with video frames (visual work instruction)',
        'Work sampling: observations at random moments in the video, category shares, confidence interval and the observations needed for a target error',
        'Before / after comparison and side-by-side, step-by-step video playback',
        'Excel report with a summary sheet, print / PDF and a .vzetud package to move a study to another computer; all studies back up into one .zip. The video and folder paths are never shared',
        'Five tabs that follow the job: Studies → Setup → Measure → Analysis → Improve. Lean tools and advanced settings open on request; without them the screens stay simple. Steps can be copied from another study, records fixed in bulk and the study approved; a short tour guides first-time users',
        'Two versions, one rule set: a serverless browser version and a Windows desktop app, both in English and Turkish. Shared test files (61 calculation cases, 86 package scenarios and the advanced analyses) check on every push that both give the same results and write the same package',
      ],
    },
  },
  {
    slug: 'durus-ergonomi-analizi',
    kurulum: {
      rehber: GH + 'durus-ergonomi/blob/main/KURULUM.md',
      paketler: GH + 'durus-ergonomi/releases',
      yollar: {
        tr: ['Windows: sessiz kurulum, Intune / SCCM / GPO ile dağıtım', 'Veri bilgisayarda kalır', 'Paket SHA256 ile doğrulanır'],
        en: ['Windows: silent install, deploy with Intune / SCCM / GPO', 'Data stays on the PC', 'Package verified with SHA256'],
      },
    },
    caseStudy: {
      tr: { role: "Bir iş istasyonunu videodan değerlendirecek tek bir yer istedim: bütün yaygın yöntemler, Excel formları ve hangi yöntemin seçileceğine rehberlik. Kapsam, web ve masaüstü sürümleri, Türkçe ve İngilizce arayüz, MCP gerekmediği ve senaryo özelliklerinin uygulamanın içinde olması benim kararlarım; kod yapay zekâ (Claude) ile yazıldı. İlk sürüm “Duruş” adıyla bir claude.ai sayfası olarak başladı." },
      en: { role: "I wanted one place to assess a workstation from video: all the common methods, Excel forms and guidance on which method to choose. The scope, the web and desktop versions, the English and Turkish interface, the decision that no MCP was needed and that scenarios belong inside the app are mine; the code was written with AI (Claude). The first version started as a claude.ai page called “Duruş”." },
    },
    method: { tr: '/tr/projeler/durus-ergonomi-analizi/yontem-ve-gizlilik/', en: '/en/projects/durus-ergonomi-analizi/method-and-privacy/' },
    name: 'Duruş – Ergonomi Analizi',
    nameEn: 'Duruş – Ergonomics Analysis',
    category: 'operasyon',
    hosting: 'desktop',
    env: 'device',
    url: 'https://durus.ysfdurak.com/',
    isaret: 'Duruş',
    langParam: true,
    repo: GH + 'durus-ergonomi',
    download: GH + 'durus-ergonomi/releases/latest',
    guides: [
      { title: 'REBA nedir, nasıl hesaplanır? Adım adım örnek', url: '/tr/rehber/reba-nasil-hesaplanir/' },
      { title: 'RULA nedir, nasıl hesaplanır? REBA ile farkı', url: '/tr/rehber/rula-nedir-reba-farki/' },
      { title: 'NIOSH kaldırma denklemi nasıl hesaplanır?', url: '/tr/rehber/niosh-kaldirma-denklemi/' },
      { title: 'OWAS nedir? Duruş kodları ve eylem kategorileri', url: '/tr/rehber/owas-nedir/' },
      { title: 'Ofis ergonomisi ve ROSA yöntemi', url: '/tr/rehber/ofis-ergonomisi-rosa/' },
      { title: 'Fine-Kinney risk analizi nasıl yapılır?', url: '/tr/rehber/fine-kinney-risk-analizi/' },
      { title: 'Gürültü maruziyeti nasıl hesaplanır?', url: '/tr/rehber/gurultu-maruziyeti-hesaplama/' },
      { title: 'Isı stresi ve WBGT nasıl hesaplanır?', url: '/tr/rehber/isi-stresi-wbgt/' },
      { title: 'Aydınlatma ölçümü nasıl yapılır?', url: '/tr/rehber/aydinlatma-olcumu-nasil-yapilir/' },
      { title: 'Titreşim maruziyeti nasıl hesaplanır?', url: '/tr/rehber/titresim-maruziyeti-hesaplama/' },
    ],
    tech: ['HTML', 'CSS', 'JavaScript', 'Electron', 'ExcelJS', 'pdfmake'],
    og: '/img/durus/og.jpg',
    video: {
      src: '/video/durus-tanitim-tr.mp4',
      poster: '/video/durus-tanitim-tr.webp',
      srcEn: '/video/durus-promo-en.mp4',
      posterEn: '/video/durus-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '43 saniyede Duruş: işi seç, videoyu tara, açıları kontrol et, sonucu gör. Gerçek bir depo görüntüsünde koliyi yerden alan çalışanın gövdesi 73° eğik; 12 kg yük ve tekrarla REBA 10. Palet yükselticiyle 6’ya iniyor.',
        en: 'Duruş in 43 seconds: pick the work, scan the video, check the angles, get the result. In real warehouse footage the worker lifts a box from the floor with the trunk bent 73°; with a 12 kg load and repetition REBA is 10. With a pallet raiser it drops to 6.',
      },
      loop: {
        src: '/video/durus-dongu-tr.mp4',
        poster: '/video/durus-dongu-tr.webp',
        srcEn: '/video/durus-loop-en.mp4',
        posterEn: '/video/durus-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Duruş kısa döngü: gerçek depo videosunun taranması, açılar, REBA 10 sonucu ve önlemle 6’ya inişi',
          en: 'Duruş short loop: scanning a real warehouse video, the angles, the REBA 10 result and the drop to 6 after the fix',
        },
      },
    },
    shots: [
      { src: '/img/durus/durus-analizi.webp', srcEn: '/img/durus/durus-analizi-en.webp', w: 1440, h: 900, alt: { tr: 'Duruş analizi: koliyi yerden alan çalışanın eklemleri gerçek bir video karesinde otomatik bulunmuş; gövde 73°, 12 kg yükle REBA 10; yanında puan bölgelerini gösteren açı çizimleri', en: 'Posture analysis: joints found automatically on a real video frame of a worker lifting a box from the floor; trunk 73°, REBA 10 with a 12 kg load; angle drawings show the score zones' } },
      { src: '/img/durus/formlar-niosh.webp', srcEn: '/img/durus/formlar-niosh-en.webp', w: 1440, h: 900, alt: { tr: 'NIOSH kaldırma: adım adım form; yatay mesafe, yükseklik, taşıma mesafesi ve dönme açısı çizimle gösterilir', en: 'NIOSH lifting: step-by-step form with drawings for horizontal distance, height, travel and twist' } },
      { src: '/img/durus/rehber.webp', srcEn: '/img/durus/rehber-en.webp', w: 1440, h: 900, alt: { tr: 'Rehber: işte olan durumlara dokununca önerilen yöntem', en: 'Guide: tap what applies to the job and get a recommended method' } },
      { src: '/img/durus/baslangic.webp', srcEn: '/img/durus/baslangic-en.webp', w: 1440, h: 900, alt: { tr: 'Başlangıç: ne değerlendirildiğine göre yöntem seçimi ve son kayıtlar', en: 'Start: choose by what you are assessing, with recent records below' } },
    ],
    demo: {
      tr: 'Hesap gerekmez: başlangıçta “Çalışma duruşu”na, sonra iş türüne dokun ve “Örnek kareyle dene”yi seç; adımları izleyince sonuç çıkar. Ya da “Kaldırılabilir ağırlık sınırı” ile NIOSH’u açıp ölçülerini gir. Kayıtlar yalnızca tarayıcında kalır; video ve fotoğraflar hiçbir sunucuya gönderilmez.',
      en: 'No account needed. The app opens in English from this page: choose “Working posture”, pick the type of work and then “Try with a sample frame”; follow the steps to the result. Or open NIOSH with “Recommended weight limit” and enter your measurements. Records stay in your browser; videos and photos are never uploaded.',
    },
    tr: {
      tagline: 'Bir iş istasyonunu videodan, fotoğraftan ya da ölçümden ergonomik olarak değerlendiren, yöntem seçiminde yol gösteren uygulama.',
      problem:
        'Ergonomi riskleri çoğu zaman gözle ve geç fark ediliyor. Değerlendirme yapılacaksa yöntemler farklı kaynaklarda, formlar kâğıtta ya da Excel’de duruyor; hangi işte hangi yöntemin kullanılacağı belirsiz, sonuçlar da somut bir önleme bağlanmıyor.',
      solution: [
        'Sahada en yaygın 11 yöntem tek yerde: REBA, RULA, OWAS, QEC hızlı maruziyet kontrolü, NIOSH, KIM kaldırma ve itme-çekme (BAuA), Liberty Mutual (Snook), OCRA, ROSA ve Nordik anketi',
        'Videodan ya da fotoğraftan kare seçip eklemleri otomatik bulma (MediaPipe, görüntü cihazdan çıkmaz) ya da elle işaretleme; fotoğraf yoksa açılar çizimden seçilir; mesafe ölçümü yapılabilir',
        'İşe uyan yöntem: iş türü seçilince RULA (oturarak, sabit istasyon), REBA (hareketli iş, kaldırma) ya da OWAS (çok sayıda duruş) açılır; formlar adım adım ilerler',
        'Rehber: işte olan durumlara dokunulur, her biri için tek bir yöntem önerilir',
        'Saha modu: fotoğraf ve kareyle tehlikeyi yerinde işaretle, analizi sonra yap',
        'Ortam ölçümleri: gürültü, titreşim, ısı stresi (WBGT), aydınlatma; çalışma yüksekliği. Uzman yöntemleri: LiFFT, DUET, HAL, Revize Strain Index',
        'İstasyon ve görev yapısı, Fine-Kinney ya da 5×5 risk tablosu, önlem takibi ve önlem sonrası yeniden ölçüm',
        'Videonun tamamını aralıklarla otomatik tarama; vardiyadaki yüksek riskli süre payı',
        'Vücut bölgesi profili: her görevin hangi bölgeyi ne kadar zorladığı',
        '“Senaryo dene”: değerleri değiştirip sonucu mevcut durumla karşılaştırma, senaryoyu önleme dönüştürme ve yeniden ölçümde beklenenle kıyaslama',
        'Basılı form düzeninde tek sayfa Excel ve PDF çıktı, açı çizimleriyle; sunucu ve hesap yok, kayıtlar cihazda kalır, yedek tek dosyada',
        'Tarayıcıda ya da internetsiz çalışan Windows masaüstü uygulaması olarak kullanılır; iki sürüm aynı kaynaktan üretilir',
        'Türkçe ve İngilizce arayüz; İngilizce sürüm Türkçe kaynaktan otomatik üretilir, raporlar seçilen dilde çıkar',
      ],
    },
    en: {
      tagline: 'An app that assesses a workstation ergonomically from video, photo or measurements, and guides the choice of method.',
      problem:
        'Ergonomic risks are usually spotted by eye, and late. When an assessment is done, the methods live in different sources and the forms on paper or in Excel; it is unclear which method fits which job, and results are not tied to concrete measures.',
      solution: [
        'The 11 most common field methods in one place: REBA, RULA, OWAS, the QEC quick exposure check, NIOSH, KIM lifting and pushing-pulling (BAuA), Liberty Mutual (Snook), OCRA, ROSA and the Nordic questionnaire',
        'Pick a frame from video or photo and find the joints automatically (MediaPipe; the image never leaves the device) or mark them by hand; without a photo the angles are picked on drawings; distances can be measured',
        'The method that fits the job: picking the type of work opens RULA (seated, fixed station), REBA (moving work, lifting) or OWAS (many postures); forms go step by step',
        'Guide: tap what applies to the job and get one recommended method for each',
        'Field mode: mark hazards on site with photos and frames, analyse later',
        'Environment: noise, vibration, heat stress (WBGT), lighting; working height. Expert methods: LiFFT, DUET, HAL, Revised Strain Index',
        'Workstation and task structure, Fine-Kinney or 5×5 risk table, action tracking and re-measurement after actions',
        'Automatic scanning of the whole video at set intervals; share of high-risk time in the shift',
        'Body region profile: how much each task loads each region',
        '“Try a scenario”: change values and compare with the current state, turn the scenario into an action and compare the re-measurement with the expected result',
        'One-page Excel and PDF output laid out like a paper form, with angle drawings; no server or account, records stay on the device, backup in one file',
        'Runs in the browser or as a Windows desktop app that works offline; both are built from the same source',
        'English and Turkish interface; the English version is generated automatically from the Turkish source, reports follow the chosen language',
      ],
    },
  },
  {
    slug: 'destek-merkezi',
    kurulum: {
      rehber: GH + 'destek-merkezi/blob/main/kurulum/KURULUM.md',
      paketler: GH + 'destek-merkezi/releases',
      yollar: {
        tr: ['Kendi sunucusunda Docker (veri kurum ağında kalır)', 'İnternetsiz kurulum paketi (SHA256 ile doğrulanır)', 'Windows hazır paketi (Node.js kurmadan, tek bilgisayar ya da Windows sunucu)'],
        en: ['Your own server with Docker (data stays on your network)', 'Offline install package (verified with SHA256)', 'Ready Windows package (no Node.js install; single PC or Windows server)'],
      },
    },
    caseStudy: {
      tr: { role: "Problem kendi operasyonumdan: destek talepleri WhatsApp’tan gelir, kayıt gün sonunda, ertesi gün ya da ertesi hafta girilir. İlk sürüm (Node sunucusu ve Access istemcisi) ile kural belgesi bendeydi; Claude ile gözden geçirip sürüm sürüm geliştirdik. Vardiyadan gelen sabit süreler, toplu ve geriye dönük giriş, aynı güne ikinci kayıt engeli, işletmenin kendi hiyerarşisi ve verimlilik ile adam-saat hesabının çıkarılması benim kararlarım; kod yapay zekâ (Claude) ile yazıldı." },
      en: { role: "The problem comes from my own operation: support requests arrive over WhatsApp and records are entered at the end of the day, the next day or the following week. I had the first version (a Node server and an Access client) and the rules document; we reviewed it with Claude and developed it release by release. Fixed durations from shifts, bulk and retroactive entry, blocking a second record for the same day, the business’s own hierarchy and dropping productivity and man-hour figures are my decisions; the code was written with AI (Claude)." },
    },
    name: 'Destek Merkezi',
    nameEn: 'Destek Merkezi – Workforce Support',
    category: 'operasyon',
    hosting: 'vps',
    env: 'personal',
    url: 'https://destek.ysfdurak.com/',
    isaret: 'Destek Merkezi',
    health: '/healthz',
    langParam: true,
    repo: GH + 'destek-merkezi',
    og: '/img/destek-merkezi/og.jpg',
    tech: ['React', 'Node.js', 'SQLite', 'Excel (SheetJS)', 'Access istemcisi', 'Docker', 'Caddy'],
    video: {
      src: '/video/destek-tanitim-tr.mp4',
      poster: '/video/destek-tanitim-tr.webp',
      srcEn: '/video/destek-promo-en.mp4',
      posterEn: '/video/destek-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '35 saniyede Destek Merkezi: B vardiyası için planlanan destek kaydı, karşı bölümün onayı, puantajla uyuşmayan kayıt ve kim kime destek verdi matrisi. Görüntüler kurgusal depo organizasyonunun örnek verisinden.',
        en: 'Destek Merkezi in 35 seconds: a planned support record for shift B, the receiving unit’s approval, a record that clashes with the timesheet and the who-supported-whom matrix. Footage uses the sample warehouse organisation’s data.',
      },
      loop: {
        src: '/video/destek-dongu-tr.mp4',
        poster: '/video/destek-dongu-tr.webp',
        srcEn: '/video/destek-loop-en.mp4',
        posterEn: '/video/destek-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Destek Merkezi kısa döngü: destek kaydı, onay kutusu, uyumsuz destekler ve dashboard',
          en: 'Destek Merkezi short loop: support entry, approval inbox, mismatched supports and dashboard',
        },
      },
    },
    shots: [
      { src: '/img/destek-merkezi/genel-bakis.webp', srcEn: '/img/destek-merkezi/genel-bakis-en.webp', w: 1400, h: 950, alt: { tr: 'Destek Merkezi genel bakış: kesinleşen ve onay bekleyen destekler, bölümler arası dağılım', en: 'Destek Merkezi overview: finalised and pending supports, distribution between 17 departments in three centres' } },
      { src: '/img/destek-merkezi/dashboard.webp', srcEn: '/img/destek-merkezi/dashboard-en.webp', w: 1440, h: 1000, alt: { tr: 'Destek Merkezi dashboard: dönem, lokasyon, vardiya ve bölüm filtreleri, özet göstergeler ve günlük destek kayıtları grafiği', en: 'Destek Merkezi dashboard: filters by period, location, shift and hierarchy, totals and a daily chart of support records' } },
      { src: '/img/destek-merkezi/toplu-giris.webp', srcEn: '/img/destek-merkezi/toplu-giris-en.webp', w: 1400, h: 950, alt: { tr: 'Toplu giriş: kişileri sabitle, birkaç günü vardiyayla tek seferde gir', en: 'Bulk entry: pin people and enter several days at once by shift' } },
      { src: '/img/destek-merkezi/hiyerarsi.webp', srcEn: '/img/destek-merkezi/hiyerarsi-en.webp', w: 1110, h: 1110, alt: { tr: 'Hiyerarşi tanımı: düzey adlarını ve derinliği işletme belirler', en: 'Hierarchy setup: the business names its own levels and depth' } },
    ],
    demo: {
      tr: 'Giriş gerekmez: kurgusal bir depo organizasyonuyla dolu, yalnızca sana ait bir alan açılır. Üstteki seçiciyle yönetici, bölüm yetkilisi ve izleyici rollerini deneyebilirsin. Alan son kullanımdan 3 gün sonra silinir.',
      en: 'No sign-in. The app opens in English from this page: you get your own workspace with a fictional warehouse organisation, with English sample data. Use the selector at the top to try the admin, department manager and viewer roles. It is deleted 3 days after last use.',
    },
    tr: {
      tagline: 'Bölümler arası işgücü desteğini kaydeden, karşı bölüme onaylatan ve puantajla karşılaştıran sistem.',
      problem:
        'Vardiyalı operasyonlarda bir bölüm diğerine personel verir; talep WhatsApp\'tan gelir, kayıt ertesi gün ya da sonraki hafta girilir. Kim kime ne kadar destek verdi belirsiz kalır, puantajla çelişen kayıtlar fark edilmez.',
      solution: [
        'Vardiyadan gelen sabit süreler, toplu ve geriye dönük giriş, aynı gün tekrar giriş engeli',
        'Karşı bölüm onayı, geri çekme ve puantajla çelişen desteklerin takibi',
        'İşletmenin belirlediği hiyerarşiye göre dashboard ve Excel/PDF raporları',
        'Türkçe ve İngilizce arayüz; raporlar ve demo verisi de seçilen dilde',
      ],
    },
    en: {
      tagline: 'Records inter-department workforce support, gets it approved by the receiving department and checks it against attendance.',
      problem:
        'In shift-based operations one department lends staff to another; the request comes over WhatsApp and the record is entered the next day or week. Who supported whom stays unclear and records that contradict attendance go unnoticed.',
      solution: [
        'Fixed durations from shifts, bulk and retroactive entry, same-day duplicate block',
        'Receiving-department approval, withdrawal and tracking of supports that contradict attendance',
        'Dashboard and Excel/PDF reports by the business\'s own hierarchy',
        'English and Turkish interface; reports and demo data follow the chosen language',
      ],
    },
  },
  {
    slug: 'ivme-oneri-kaizen',
    kurulum: {
      rehber: GH + 'ivme-oneri-kaizen/blob/main/kurulum/KURULUM.md',
      paketler: GH + 'ivme-oneri-kaizen/releases',
      yollar: {
        tr: ['Kurumun Cloudflare hesabı (en az bakım)', 'Kendi sunucusunda Docker (veri kurum ağında kalır)', 'İnternetsiz kurulum paketi (SHA256 ile doğrulanır)'],
        en: ["Your organisation's Cloudflare account (least upkeep)", 'Your own server with Docker (data stays on your network)', 'Offline install package (verified with SHA256)'],
      },
    },
    caseStudy: {
      tr: { role: "Şirketimdeki öneri sisteminin sorunlarını gördüm ve İvme’yi “bir öneri sistemi nasıl olmalı” sorusuyla, şirkete ait hiçbir şey içermeyen genel bir ürün olarak tasarladım. Uygulanamayan önerinin kazanç adımına gitmemesi, devirlerin geri alınabilmesi, vardiya yerine lokasyon, öneri içeriğinin dış yapay zekâya hiç gitmemesi ve yapay zekâ bağlantısının kurumda varsayılan kapalı geldiği tek paket benim kararlarım; kod yapay zekâ (Claude) ile yazıldı." },
      en: { role: "I saw the problems of the suggestion system at my company and designed İvme as a generic product around the question “how should a suggestion system work?”, with nothing taken from the company. Closing ideas that could not be implemented before the savings step, undoable handovers, location instead of shift, never sending proposal content to an external AI and a single package whose AI connection is off by default in company installs are my decisions; the code was written with AI (Claude)." },
    },
    name: 'İvme – Öneri ve Kaizen Merkezi',
    nameEn: 'İvme – Suggestion and Kaizen Centre',
    category: 'operasyon',
    hosting: 'vps',
    env: 'personal',
    url: 'https://ivme.ysfdurak.com/',
    isaret: 'İvme',
    urlEn: 'https://ivme-en.ysfdurak.com/',
    repo: GH + 'ivme-oneri-kaizen',
    guides: [
      { title: 'Kaizen nedir? Çalışan öneri sistemi nasıl kurulur?', url: '/tr/rehber/kaizen-oneri-sistemi-nasil-kurulur/' },
      { title: '5S nedir? Adımları, depo örneği ve kontrol listesi', url: '/tr/rehber/5s-nedir/' },
      { title: '7 israf nedir? İsraf çeşitleri ve örnekleri', url: '/tr/rehber/7-israf-nedir/' },
    ],
    tech: ['React', 'TypeScript', 'Cloudflare Workers', 'D1 (SQLite)', 'MCP'],
    og: '/img/ivme/og.jpg',
    video: {
      src: '/video/ivme-tanitim-tr.mp4',
      poster: '/video/ivme-tanitim-tr.webp',
      srcEn: '/video/ivme-promo-en.mp4',
      posterEn: '/video/ivme-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '40 saniyede İvme: çalışan önerisini telefondan verir, öneri değerlendirme, aksiyon ve kazanç onayından geçer, panoda ve raporda izlenir. Görüntüler canlı demonun örnek verisinden.',
        en: 'İvme in 40 seconds: an employee submits an idea from their phone, it moves through review, action and savings approval, and shows up on the board and in reports. Footage uses the live demo’s sample data.',
      },
      loop: {
        src: '/video/ivme-dongu-tr.mp4',
        poster: '/video/ivme-dongu-tr.webp',
        srcEn: '/video/ivme-loop-en.mp4',
        posterEn: '/video/ivme-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'İvme kısa döngü: telefondan öneri girişi, çalışma merkezi, durum panosu ve kazanç raporu',
          en: 'İvme short loop: submitting an idea on a phone, the work centre, the status board and the savings report',
        },
      },
    },
    shots: [
      { src: '/img/ivme/calisma-merkezi.webp', srcEn: '/img/ivme/calisma-merkezi-en.webp', w: 1440, h: 900, alt: { tr: 'İvme çalışma merkezi: toplam öneri, beni bekleyenler, tamamlananlar, onaylı kazanç ve geciken işler', en: 'İvme work centre: total proposals, items waiting on me, completed work, approved savings and overdue items' } },
      { src: '/img/ivme/durum-panosu.webp', srcEn: '/img/ivme/durum-panosu-en.webp', w: 1440, h: 900, alt: { tr: 'Durum panosu: önerilerin aşamalara dağılımı ve en çok öneri bekleyen kişiler, gecikmelerle birlikte', en: 'Status board: proposals by stage and the people with the most open items, with overdue counts' } },
      { src: '/img/ivme/oneri-detayi.webp', srcEn: '/img/ivme/oneri-detayi-en.webp', w: 1440, h: 900, alt: { tr: 'Öneri detayı: sıradaki adım, sorumlu, hedef süre, problem ve çözüm önerisi', en: 'Proposal detail: next step, owner, target time, problem and proposed solution' } },
      { src: '/img/ivme/giris.webp', srcEn: '/img/ivme/giris-en.webp', w: 1440, h: 900, alt: { tr: 'Canlı demo girişi: rol seçerek şifresiz deneme', en: 'Live demo sign-in: pick a role, no password' } },
    ],
    demo: {
      tr: 'Bir rol seç (çalışan, değerlendirici, müdür, İK ya da yönetici) ve şifresiz gir. Sana özel bir alan açılır: örnek bir şirketin 45 önerisi yüklü, başka ziyaretçiler yazdıklarını ve eklediklerini görmez. Veriler her gece silinir, kimseye e-posta gitmez.',
      en: 'Pick a role (employee, reviewer, manager, HR or admin) and enter without a password. You get your own space with 45 sample proposals in English; other visitors cannot see what you write or attach. Data is deleted nightly and no email is sent.',
    },
    tr: {
      tagline: 'Çalışan önerisini değerlendirmeden aksiyona, kazanca, puana ve ödüle kadar tek akışta yöneten öneri sistemi.',
      problem:
        'Kâğıtta ya da e-posta zincirinde yürüyen öneri sistemlerinde öneri kaybolur, kimde beklediği bilinmez, kazanç ölçülmez, öneren geri bildirim alamaz. Bu yüzden katılım birkaç ayda söner.',
      solution: [
        'Uçtan uca akış: ön değerlendirme, bölüm değerlendirmesi, aksiyon, kazanç, müdür onayı, puanlama. Uygulanamayan öneri ayrı kapanır',
        'Her aşamanın sorumlusu ve hedef süresi var. Gecikmeler panoda görünür, değerlendiricilere günlük tek özet e-posta gider',
        'IT ve Teknik İşler gibi destek birimlerinde bekleyen işler talep numarasıyla izlenir. İş devri tek tek ya da toplu yapılır ve geri alınabilir',
        'Net kazanç (uygulama maliyeti düşülmüş), toplamı 100 olan puan tablosu ve A–E sınıfı, sınıfa göre otomatik ödül önerisi ve İK onayı',
        'Katılım istatistikleri ve yıl/ay filtreli rapor oluşturucu. Anonim öneri, kampanya, önce/sonra fotoğrafı, benzer öneri uyarısı',
        'Öneri sınıfları, nedenler, puan kriterleri, hedef süreler ve para birimi (TL, Euro, Dolar, Sterlin) Tanımlar ekranından değişir. Kullanıcılar ve eski öneriler Excel ile aktarılır, aktarım geri alınabilir',
        'Tek paket: kurum içi yapay zekâya bağlanan salt okuma MCP katmanı bir ayarla açılır, kurumda varsayılan kapalı. Öneri içeriği dış yapay zekâya gitmez',
      ],
    },
    en: {
      tagline: 'A suggestion system that runs each employee idea through one workflow: review, action, savings, scoring and reward.',
      problem:
        'When suggestions run on paper or in email threads they get lost: nobody knows who has them, savings go unmeasured and the person who made the suggestion never hears back. Participation fades within months.',
      solution: [
        'End-to-end workflow: screening, department review, action, savings, manager approval and scoring. Ideas that cannot be implemented close separately',
        'Every stage has an owner and a target time. Overdue work shows on the board, and reviewers get a single daily digest email',
        'Items waiting on support units such as IT or Technical Services are tracked with ticket numbers. Handovers work one by one or in bulk and can be undone',
        'Net savings (after implementation cost), a 100-point scoring table with A–E grades, automatic reward proposals by grade and HR approval',
        'Participation statistics and a report builder with year/month filters. Anonymous ideas, campaigns, before/after photos, similar-idea warnings',
        'Categories, reasons, scoring criteria, target times and currency (lira, euro, dollar, pound) are set in the admin screens. Users and past suggestions import from Excel, and imports can be undone',
        'One package: a read-only MCP layer for in-house AI is switched on by a setting and is off by default in company installs. Suggestion content never goes to an external AI',
      ],
    },
  },

  // ── İş ve ekip ───────────────────────────────────────────────────
  {
    slug: 'emanet',
    kurulum: {
      rehber: GH + 'emanet/blob/main/kurulum/KURULUM.md',
      paketler: GH + 'emanet/releases',
      yollar: {
        tr: ['Kendi sunucusunda Docker (veri kurum ağında kalır)', 'İnternetsiz kurulum: imaj arşivi, SHA256 ile doğrulanır', 'Claude bağlantısı (MCP) kurumda varsayılan kapalı; açmak bir ayar'],
        en: ['Your own server with Docker (data stays on your network)', 'Offline install: image archive, verified with SHA256', 'The Claude connection (MCP) is off by default in company installs; one setting turns it on'],
      },
    },
    name: 'Emanet',
    category: 'operasyon',
    hosting: 'vps',
    env: 'personal',
    url: 'https://emanet.ysfdurak.com/',
    langParam: true, // uygulama ?lang=en okur
    isaret: 'Emanet',
    health: '/healthz',
    repo: GH + 'emanet',
    tech: ['Python', 'FastAPI', 'scikit-learn', 'SQLite', 'MCP', 'Docker', 'Caddy'],
    og: '/img/emanet/og.jpg',
    ogEn: '/img/emanet/og-en.jpg',
    video: {
      src: '/video/emanet-tanitim-tr.mp4',
      poster: '/video/emanet-tanitim-tr.webp',
      srcEn: '/video/emanet-promo-en.mp4',
      posterEn: '/video/emanet-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Emanet: Depoda bilgi tek kişide kalmasın: destek çağrılarını doğru kişiye yönlendiren, “o kişi giderse ne durur?” haritasını çıkaran ve çapraz eğitim planı öneren uygulama.',
        en: 'Emanet in 28 seconds: Keep knowledge from staying with one person in the warehouse: an app that routes support calls to the right person, maps “what stops if that person leaves?” and suggests a cross-training plan.',
      },
      loop: {
        src: '/video/emanet-dongu-tr.mp4',
        poster: '/video/emanet-dongu-tr.webp',
        srcEn: '/video/emanet-loop-en.mp4',
        posterEn: '/video/emanet-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Emanet kısa döngü: bugün, risk haritası ve ya giderse',
          en: 'Emanet short loop: today, risk map and if someone is away',
        },
      },
    },
    shots: [
      { src: '/img/emanet/bugun.webp', srcEn: '/img/emanet/bugun-en.webp', w: 1440, h: 900, alt: { tr: 'Bugün: yedeksiz kritik konular, sık arızalanan cihaz ve vardiya beklemesi; her satırdan yapılacak işe tek tıkla geçiş', en: 'Today: critical topics without backup, a device that keeps failing and shift waiting; each row opens the task in one click' } },
      { src: '/img/emanet/risk.webp', srcEn: '/img/emanet/risk-en.webp', w: 1440, h: 900, alt: { tr: 'Risk haritası: son 90 günde işi fiilen kimin çözdüğüne göre en riskli konular; kâğıtta bilen ile pratikte çözen sayısı', en: 'Risk map: the riskiest topics by who actually resolved the work in the last 90 days; people who can do it on paper versus in practice' } },
      { src: '/img/emanet/giderse.webp', srcEn: '/img/emanet/giderse-en.webp', w: 1440, h: 900, alt: { tr: 'Ya giderse: bir kişi 21 gün yokken yedeksiz kalan konu, kaç çağrının ona düşeceği ve beklenen ek bekleme', en: 'If someone is away: topics left without backup when one person is away for 21 days, how many calls would fall to them and the expected extra waiting' } },
      { src: '/img/emanet/plan.webp', srcEn: '/img/emanet/plan-en.webp', w: 1440, h: 900, alt: { tr: 'Eğitim planı: 60 saatlik bütçeyle kırmızı konu sayısı 4’ten 0’a; kişi başı haftalık sınırla haftalara yayılmış takvim', en: 'Training plan: with a 60-hour budget, red topics drop from 4 to 0; a schedule spread over weeks with a weekly limit per person' } },
      { src: '/img/emanet/cagri.webp', srcEn: '/img/emanet/cagri-en.webp', w: 1440, h: 900, alt: { tr: 'Çağrı aç (Usta): sorunu kendi cümlenle yaz, model konuyu tahmin eder; emin değilse sorar', en: 'Open a call (Usta): describe the problem in your own words and the model predicts the topic; when unsure, it asks' } },
    ],
    mcp: {
      url: 'https://emanet.ysfdurak.com/mcp',
      tools: 20,
      gorsel: false, // Claude içi ekran görüntüsü yok; uygulama görüntüleri galeride
      lead: {
        tr: "Emanet bir MCP sunucusu da sunar. Claude'a bağladığında hangi işlerin tek kişiye bağlı olduğunu, biri yokken ne olacağını, çağrıların nasıl çözüldüğünü ve riski en çok düşüren eğitim planını sohbetten sorabilirsin. Herkese açık bağlantı salt okunurdur ve sentetik demo verisiyle çalışır; giriş gerekmez.",
        en: 'Emanet also runs an MCP server. Connect it to Claude to ask which work depends on one person, what happens when someone is away, how calls were solved and which training plan cuts the risk most. The public connection is read-only and uses synthetic demo data; no sign-in is needed.',
      },
      steps: {
        tr: 'Claude → Ayarlar → Bağlayıcılar → Özel bağlayıcı ekle|Ad: Emanet, adres: aşağıdaki MCP adresi|Bağlan (giriş ya da izin ekranı yok)|Yeni sohbette bir örnek dene',
        en: 'Claude → Settings → Connectors → Add custom connector|Name: Emanet, URL: the MCP address below|Connect (no sign-in or consent screen)|Try an example in a new chat',
      },
      prompts: {
        tr: ['Emanet’te hangi konular tek kişiye bağlı?', 'Elif iki hafta yoksa ne olur?', '“Yazıcı çevrimdışı” çağrıları daha önce nasıl çözüldü?', '40 saatlik bir çapraz eğitim planı öner'],
        en: ['Which topics in Emanet depend on a single person?', 'What happens if Elif is away for two weeks?', 'How were “printer offline” calls solved before?', 'Suggest a 40-hour cross-training plan'],
      },
    },
    demo: {
      tr: 'Hesap gerekmez. Kurgusal bir deponun (Yıldız Ev & Yaşam) 28 kişisi ve altı aylık çağrılarıyla açılır. “Bugün” ekranındaki 30 saniyelik turla başla: bir çağrı aç, bir kişi üç hafta yoksa neyin durduğunu gör, 60 saatlik eğitim planı çıkar. İlk değişiklikte sana ait bir kopya açılır; başka ziyaretçiler görmez, kopya 24 saat sonra silinir ve demo her gece yeniden üretilir.',
      en: 'No account needed. It opens with 28 people and six months of calls from a fictional warehouse (Yıldız Ev & Yaşam). Start with the 30-second tour on the “Today” screen: open a call, see what stops if one person is away for three weeks, build a 60-hour training plan. Your first change opens a copy of your own; other visitors do not see it, it is deleted after 24 hours and the demo is regenerated every night.',
    },
    tr: {
      tagline: 'Depoda bilgi tek kişide kalmasın: destek çağrılarını doğru kişiye yönlendiren, “o kişi giderse ne durur?” haritasını çıkaran ve çapraz eğitim planı öneren uygulama.',
      problem:
        'Depoda bazı işleri fiilen tek bir kişi çözer; kâğıtta üç kişi bilir görünür ama o kişi izne çıkınca ya da ayrılınca çağrılar beklemeye başlar. Destek çağrıları da çoğu zaman yanlış ekibe gider, çözüm yolu yazılmaz ve aynı sorun her seferinde baştan çözülür. Kimin neye bağlı olduğu ancak bir şey durduğunda ortaya çıkar.',
      solution: [
        'Usta: sorunu kendi cümlenle yazarsın, geçmiş çağrılardan öğrenen model konuyu tahmin eder (emin değilse sorar), vardiyada olan uygun kişiyi seçer ve sorunun daha önce nasıl çözüldüğünü gösterir',
        'Yük tek kişiye yığılmaz: uzmanın üzerinde 3+ açık çağrı varsa ya da vardiyada konunun %60’ından fazlasını tek başına çözüyorsa çağrı konuyu bilen başka birine gider',
        'Risk haritası beyana değil, son 90 günde işi fiilen kimin çözdüğüne dayanır: yedeksiz konu, yazılı çözüm, pratikten kopmuş yedek, vardiya boşluğu',
        '“Ya giderse”: bir kişi belirli bir süre yoksa hangi konular yedeksiz kalır, kaç çağrı ona düşer, beklenen ek bekleme ne olur',
        'Eğitim planı: verilen saat bütçesiyle riski en çok azaltan adımlar (çözümü karta yazmak, yeni kişi yetiştirmek, eski bilgiyi tazelemek); kişi başı haftalık sınırla haftalara yayılmış takvim ve takibi',
        'Devir süreci: ayrılan kişinin işleri aşamalarla devredilir, her aşama gerçek çağrıyla ölçülür; çıkışa yetişme kontrolü ve tutanak',
        'Otomasyon: kilit açma, kurulum talebi, toplu arıza gibi çağrılar üç seviyeli yetkiyle insansız çözülür; Teams, kimlik ve kurulum sistemleri demoda simüle edilir',
        'Gerçek veriyle sınandı: bir BT şirketinin ServiceNow kaydı (24.905 olay) sütun adları değiştirilmeden yüklendi; puanlanan 286 konunun hepsinde sonuç ayrı bir hesapla aynı çıktı',
        'Aynı çekirdek MCP sunucusu olarak da çalışır (28 araç; herkese açık bağlantı salt okunur, 20 araç); Türkçe ve İngilizce arayüz',
      ],
    },
    en: {
      tagline: 'Keep knowledge from staying with one person in the warehouse: an app that routes support calls to the right person, maps “what stops if that person leaves?” and suggests a cross-training plan.',
      problem:
        'In a warehouse some work is in practice resolved by a single person; on paper three people know it, but when that person goes on leave or quits, calls start waiting. Support calls often go to the wrong team, the fix is not written down and the same problem is solved from scratch every time. Who depends on whom only shows when something stops.',
      solution: [
        'Usta: you describe the problem in your own words; a model trained on past calls predicts the topic (asks when unsure), picks a suitable person on shift and shows how the problem was solved before',
        'Work does not pile onto one person: if the expert has 3+ open calls or alone resolves more than 60% of the topic on that shift, the call goes to someone else who knows it',
        'The risk map is based not on what people claim but on who actually resolved the work in the last 90 days: topics without backup, written solutions, backups out of practice, shift gaps',
        '“If someone is away”: which topics are left without backup while one person is away, how many calls would fall to them and the expected extra waiting',
        'Training plan: the steps that cut risk most within an hour budget (writing the fix on a card, training a new person, refreshing old knowledge); a schedule spread over weeks with a weekly limit per person, and tracking',
        'Handover: a leaver’s work is handed over in stages, each stage measured with real calls; a check that it finishes before the last day, and a record',
        'Automation: calls such as unlocking accounts, installation requests and mass outages are resolved without a person under three permission levels; Teams, identity and installation systems are simulated in the demo',
        'Tested on real data: an IT company’s ServiceNow log (24,905 incidents) was loaded with its column names unchanged; for all 286 scored topics the result matched a separate calculation',
        'The same core runs as an MCP server (28 tools; the public connection is read-only with 20 tools); English and Turkish interface',
      ],
    },
    decisions: {
      tr: [
        'Risk beyana değil kayda dayanır: “kim biliyor?” anketi yerine işi fiilen kimin çözdüğü sayılır; kâğıtta bilen ile pratikte çözen ayrı gösterilir',
        'Usta ile Emanet birbirine karşı çalışmasın diye yönlendirme açık bir kuralla dengelenir: model “kime verilirdi”yi öğrenir, kural tek kişiye yığılmayı keser',
        'Eğitim planı saat bütçesiyle kurulur ve depo gerçeğine uyar: personel iş varken uzun süre eğitime çekilemez, bu yüzden kısa oturumlar ve kişi başı haftalık sınır',
        'Gerçek çağrı metinleri siteye yüklenmez; kendi verisiyle denemek isteyen uygulamayı kendi bilgisayarında ya da sunucusunda kurar, veri makineden çıkmaz',
        'Kalıcı veri ve sürekli açık MCP sunucusu gerektiği için kendi sunucumda (VPS) konteynerde çalışır; kurumda MCP varsayılan kapalıdır',
      ],
      en: [
        'Risk rests on records, not claims: instead of a “who knows this?” survey it counts who actually resolved the work; knowing on paper and resolving in practice are shown separately',
        'So that Usta and Emanet do not work against each other, routing is balanced by an explicit rule: the model learns “who it would have gone to”, the rule stops work piling onto one person',
        'The training plan is built on an hour budget and fits warehouse reality: staff cannot be pulled into training for long while there is work, hence short sessions and a weekly limit per person',
        'Real call texts are never uploaded to the site; to try it with your own data you install the app on your own computer or server and the data never leaves the machine',
        'It needs persistent data and an always-on MCP server, so it runs in a container on my own server (VPS); in company installs MCP is off by default',
      ],
    },
  },
  {
    slug: 'pusula',
    caseStudy: {
      tr: { role: "İşlerin e-posta, mesaj ve Excel arasında dağıldığını görüp şirkette birkaç kişiyle denemek için başladım. Neyin ekleneceği, neyin çıkarılacağı, Outlook’a uygun bildirimler, Google ile giriş ve MCP araç listesi benim kararlarım; kod yapay zekâ (Claude) ile yazıldı. Pusula, aynı çekirdek üzerinde web ve MCP ikili yapısını ilk kurduğum proje." },
      en: { role: "I started it after seeing work scattered across email, chat and Excel, to trial it with a few people at my company. What to add and what to remove, Outlook-friendly notifications, Google sign-in and the MCP tool list are my decisions; the code was written with AI (Claude). Pusula is the first project where I set up the web + MCP dual structure on one core." },
    },
    name: 'Pusula',
    category: 'ekip',
    featured: true,
    hosting: 'vps',
    env: 'personal',
    url: 'https://pusula.ysfdurak.com/',
    isaret: 'Pusula',
    health: '/healthz',
    langParam: true,
    repo: GH + 'pusula-is-takip',
    tech: ['React', 'Node.js', 'SQLite', 'Google OAuth', 'MCP', 'MCP Apps', 'Docker', 'Caddy'],
    og: '/img/pusula/og.jpg',
    video: {
      src: '/video/pusula-tanitim-tr.mp4',
      poster: '/video/pusula-tanitim-tr.webp',
      srcEn: '/video/pusula-promo-en.mp4',
      posterEn: '/video/pusula-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '35 saniyede Pusula: hızlı iş ekleme, ekip panosu, statü panosunda işi başlatma ve ilk termini kaybetmeyen iş ayrıntısı. Görüntüler kurgusal depo ekibinin örnek verisinden.',
        en: 'Pusula in 35 seconds: quick task entry, the team board, starting work on the status board and a task detail that keeps the first due date. Footage uses the sample warehouse team’s data.',
      },
      loop: {
        src: '/video/pusula-dongu-tr.mp4',
        poster: '/video/pusula-dongu-tr.webp',
        srcEn: '/video/pusula-loop-en.mp4',
        posterEn: '/video/pusula-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Pusula kısa döngü: hızlı iş ekleme, ekip panosu, statü panosu ve iş ayrıntısı',
          en: 'Pusula short loop: quick task entry, team board, status board and task detail',
        },
      },
    },
    shots: [
      { src: '/img/pusula/ekip-panosu.webp', srcEn: '/img/pusula/ekip-panosu-en.webp', w: 1440, h: 900, alt: { tr: 'Pusula ekip panosu: açık, geciken, bugün teslim ve tamamlanan işler', en: 'Pusula team board: open, overdue, due today and completed tasks' } },
      { src: '/img/pusula/claude-panom.webp', srcEn: '/img/pusula/claude-panom-en.webp', w: 1392, h: 1100, alt: { tr: "Claude sohbetinin içinde açılan Pusula panosu: Başla, Tamamla ve Ayrıntı düğmeleri", en: 'Pusula board opened inside a Claude chat, with Start, Complete and Details buttons' } },
      { src: '/img/pusula/benim-panom.webp', srcEn: '/img/pusula/benim-panom-en.webp', w: 1440, h: 900, alt: { tr: 'Benim panom: kişinin bugünkü gündemi ve hızlı iş ekleme', en: 'My board: personal agenda for today and quick task entry' } },
    ],
    demo: {
      tr: 'Örnek veriyle dene: hesap istemeden sana ait, kurgusal bir depo ekibiyle dolu bir çalışma alanı açılır ve 24 saat sonra silinir. Google ile girersen alan 7 gün kalır ve Claude’a bağlayabilirsin. Gerçek kimseye e-posta gitmez.',
      en: 'Try with sample data: no account needed, you get your own workspace with a fictional warehouse team, deleted after 24 hours; from this page the app and its sample data open in English. Sign in with Google to keep it for 7 days and connect Claude. No email is sent to anyone.',
    },
    mcp: {
      url: 'https://pusula.ysfdurak.com/mcp',
      tools: 15, // ziyaretçinin gördüğü: 13 iş aracı + pano + geri bildirim (kullanım istatistiği yalnız yöneticide)
      lead: {
        tr: "Pusula bir MCP sunucusu da sunar. Claude'a bağladığında sohbetten iş açabilir, durum değiştirebilir; panon sohbetin içinde tıklanabilir arayüz olarak açılır.",
        en: 'Pusula also runs an MCP server. Connect it to Claude to create and update tasks from the chat; your board opens as a clickable UI inside the conversation.',
      },
      steps: {
        tr: 'Claude → Ayarlar → Bağlayıcılar → Özel bağlayıcı ekle|Ad: Pusula, adres: aşağıdaki MCP adresi|Bağlan → Google ile gir → izin ekranında İzin ver|Yeni sohbette bir örnek dene',
        en: 'Claude → Settings → Connectors → Add custom connector|Name: Pusula, URL: the MCP address below|Connect → sign in with Google → Allow|Try an example in a new chat',
      },
      prompts: {
        tr: ['Pusula\'da panomu göster', 'Bu hafta geciken işler neler?', "Yarın termin tarihli 'Rampa kapasitesi raporu' diye bir iş aç", 'Ekibin durumunu özetle'],
        en: ['Show my board in Pusula', 'Which tasks are overdue this week?', "Create a task 'Dock capacity report' due tomorrow", "Summarise the team's status"],
      },
    },
    tr: {
      tagline: 'Türkçe iş ve ekip takip uygulaması; web arayüzünden ve Claude sohbetinin içinden kullanılabilir.',
      problem:
        'Operasyon ekiplerinde işler e-posta, mesaj ve Excel arasında dağılır; kimin neyle meşgul olduğu ve neyin geciktiği görünmez. Hazır araçlar ise ya fazla karmaşık ya da Türkçe çalışan ekiplere uygun değil.',
      solution: [
        'Kişisel pano, ekip panosu ve iş listesi: geciken, bugün teslim ve açık işler tek bakışta',
        'Termin değişiklikleri korunur: ilk hedef tarih ve tüm revizyonlar görünür kalır',
        'Aynı çekirdek iki kapıdan çalışır: web arayüzü ve MCP sunucusu. Kurallar ve yetkiler ikisinde de aynıdır',
        "Claude'a bağlanınca 15 araçla (13 iş aracı, pano ve geri bildirim) iş açılır, durum değiştirilir; pano sohbetin içinde tıklanabilir arayüz olarak açılır",
        'Google ile giriş, OAuth 2.1 ile Claude yetkilendirmesi; üye yönetimi, silme ve ekler bilerek yapay zekâya açılmadı',
        'Ziyaretçilere kişiye özel, süreli demo alanı; kullanım ölçümü takma kimlikle ve içerik olmadan',
        'Türkçe ve İngilizce web arayüzü; demo alanı seçilen dilde açılır',
      ],
    },
    en: {
      tagline: 'A task and team tracker for operations teams, usable from the web and from inside a Claude chat. English and Turkish.',
      problem:
        "In operations teams, work is scattered across email, chat and Excel; nobody sees who is busy with what or what is running late. Off-the-shelf tools are either too complex or not suited to Turkish-speaking teams.",
      solution: [
        'Personal board, team board and task list: overdue, due-today and open work at a glance',
        'Deadline changes are kept: the original target date and every revision stay visible',
        'One core, two doors: the web UI and an MCP server share the same rules and permissions',
        'Connected to Claude, 15 tools (13 task tools, the board and feedback) create and update tasks, and the board opens as a clickable UI inside the chat',
        'Google sign-in and OAuth 2.1 for Claude; member management, deletion and attachments are deliberately not exposed to AI',
        'Visitors get a personal, time-limited demo workspace; usage is measured under a pseudonym and without content',
        'English and Turkish web interface; the demo workspace opens in the chosen language (Claude tools are in Turkish)',
      ],
    },
  },
  {
    slug: 'aday-atolyesi',
    caseStudy: {
      tr: { role: "Adayların iş görüşmelerine kendi kendine hazırlanabilmesi için kurdum. Kapsamı ben belirledim, Claude’a uzman gözüyle yaptırdığım incelemede çıkan eksiklerden hangilerinin düzeltileceğini ben seçtim; vaka içerikleri ve kod yapay zekâ (Claude) ile yazıldı. Arayüzün Türkçe kalması ve tek puan verilmemesi de benim kararlarım." },
      en: { role: "I built it so candidates can prepare for job interviews on their own. I set the scope and chose which gaps from an expert-eye review I had Claude do would be fixed; the case content and the code were written with AI (Claude). Keeping the interface in Turkish and never giving a single score are also my decisions." },
    },
    name: 'Aday Atölyesi',
    category: 'ekip',
    turkishOnly: {
      en: 'Built for candidates applying to jobs in Turkey: the aptitude tests (including verbal reasoning in Turkish), 20 company cases with Word/Excel files and the HR review are in Turkish, so the app stays in Turkish. “Try it” opens an English guide that explains every screen, and one sample case (Koru Distribution) is fully in English.',
    },
    hosting: 'vps',
    env: 'personal',
    url: 'https://aday.ysfdurak.com/workspace',
    isaret: 'Aday Atölyesi',
    langParam: true,
    repo: GH + 'aday_atolyesi',
    guides: [{ title: 'STAR tekniği ve yetkinlik bazlı mülakat soruları', url: '/tr/rehber/star-teknigi-yetkinlik-mulakati/' }],
    tech: ['JavaScript', 'Cloudflare Workers', 'D1 (SQLite)', 'R2'],
    og: '/img/aday-atolyesi/og.jpg',
    shots: [
      { src: '/img/aday-atolyesi/vaka-calismasi.webp', srcEn: '/img/aday-atolyesi/vaka-calismasi-en.webp', w: 1440, h: 900, alt: { tr: 'Vaka çalışması: solda kurgusal şirket belgeleri, sağda çıktı bazında cevap alanları, kelime sayacı ve süre tutucu', en: 'The English sample case (Koru Distribution) with the English guide open: company file on the left, numbered outputs on the right; English labels sit under the Turkish menus and headings' } },
      { src: '/img/aday-atolyesi/hazirlik-plani.webp', srcEn: '/img/aday-atolyesi/hazirlik-plani-en.webp', w: 1440, h: 900, alt: { tr: 'Hazırlık planı: hedef pozisyona göre bugün yapılacak tek adım ve günün bütün adımları', en: 'Preparation plan for a warehouse operations role: one next step for today, then the full day plan; the guide explains how the plan is built' } },
      { src: '/img/aday-atolyesi/olcutlu-degerlendirme.webp', srcEn: '/img/aday-atolyesi/olcutlu-degerlendirme-en.webp', w: 1440, h: 900, alt: { tr: 'İK değerlendirme formu: her ölçüt için 0–3 seviye ve seviye tanımı', en: 'HR review form with the English guide open: each criterion gets a level from 0 (Not yet) to 3 (Evidenced) and an optional evidence note' } },
      { src: '/img/aday-atolyesi/giris.webp', srcEn: '/img/aday-atolyesi/giris-en.webp', w: 1440, h: 900, alt: { tr: 'Canlı demo girişi: aday, İK değerlendiricisi ya da pilot yöneticisi olarak şifresiz deneme', en: 'Live demo sign-in: pick candidate, HR reviewer or pilot admin, no password; the guide says what each role can try' } },
    ],
    demo: {
      tr: 'Hesap ve ayarlar → Giriş yap ile bir rol seç (aday, İK değerlendiricisi ya da pilot yöneticisi), şifre yok. Örnek teslimler yüklü; aday olarak hazır kurgusal örnek dosyayı teslim edebilir, değerlendirici olarak ölçütlü geri bildirim yazabilirsin. Üç rol de tarayıcına özel ayrı bir alanda çalışır, başka ziyaretçiler göremez; kendi dosyan yüklenmez ve kayıtlar her gece silinir.',
      en: 'Go to Account and settings → Sign in and pick a role (candidate, HR reviewer or pilot admin), no password. Sample submissions are loaded: submit the ready-made fictional sample file as a candidate or write criteria-based feedback as a reviewer. All three roles run in a space private to your browser that other visitors cannot see; your own files cannot be uploaded and records are deleted every night.',
    },
    tr: {
      tagline: 'İş adaylarının hedef pozisyona göre sınav, vaka ve mülakata hazırlandığı; İK’nın teslimleri ölçütle değerlendirdiği çalışma alanı.',
      problem:
        'Adaylar sınav pratiği, vaka çalışması ve mülakat hazırlığını dağınık kaynaklarla yapıyor; geri bildirim ya hiç gelmiyor ya da “iyi/kötü” düzeyinde kalıyor. İK tarafında vaka teslimleri e-postayla dolaşıyor, değerlendirme kişiden kişiye değişiyor ve kimin dosyasının ne kadar beklediği görünmüyor.',
      solution: [
        'Hedef pozisyon ve tarihe göre günlük hazırlık planı; her gün tek bir sonraki adım',
        'Üç atölye: sayısal/sözel/şekil sınav pratiği, mizaç tercihleri (üç kısa oturum) ve role özgü karar soruları',
        'Kurgusal şirket vakaları: belgeler ve cevaplar yan yana, Word/Excel çalışma dosyaları, referans çözümle karşılaştırma',
        'Deneyim örnekleri, mülakat dosyası ve prova; CV ile ilan karşılaştırması',
        'İK değerlendirmesi: her ölçüt için 0–3 seviye, çıktı bazında dayanaklı not; seviyeler tek puana dönüştürülmez',
        'Teslim dosyası ekranda açılır; kör değerlendirme, bekleme süresi ve hedef süre uyarısı, toplu atama',
        'Yapay zekâ çağrısı yok; çalışmalar tarayıcıda, istenirse hesaba otomatik kaydedilir',
      ],
    },
    en: {
      tagline: 'A workspace where job candidates prepare for tests, case exercises and interviews for a target role, and HR reviews submissions against criteria.',
      problem:
        'Candidates prepare for aptitude tests, case exercises and interviews with scattered resources, and feedback either never comes or stops at “good/bad”. On the HR side, case submissions circulate by email, reviews vary from person to person and nobody sees how long a file has been waiting.',
      solution: [
        'Daily preparation plan based on the target role and date, with one clear next step each day',
        'Three workshops: numerical/verbal/abstract test practice, work-style preferences (three short sessions) and role-specific decision questions',
        'Fictional company cases: documents and answers side by side, Word/Excel working files, comparison with a reference solution',
        'Experience examples, interview file and rehearsal; CV vs. job posting comparison',
        'HR review: a 0–3 level per criterion and evidence-based notes per output; levels are never turned into a single score',
        'Submissions open on screen; blind review, waiting time and target-time alerts, bulk assignment',
        'No AI calls; work stays in the browser and can be saved to an account automatically',
      ],
    },
    decisions: {
      tr: [
        'Arayüz Türkçe kaldı: sözel sorular Türkçe dil bilgisine, vakalar Türkiye’deki işe alım bağlamına dayanır. İngilizce okuyan ziyaretçi için ekranları anlatan bir rehber ve tamamen İngilizce bir örnek vaka eklendi.',
        'Tek puan yok: sınav performansı, kendi beyanına dayalı tercihler ve senaryo seçimleri farklı türde kanıttır. Birleştirmek, verinin taşımadığı bir kesinlik iddia eder. İK da her ölçütü 0–3 düzeyle ve yazılı dayanakla değerlendirir.',
        'Referans çözüm teslimden sonra açılır ve tek “doğru” cevap yerine savunulabilir alternatifleri gösterir. Vakalar akıl yürütmeyi ölçer: Koru Dağıtım’da toplam dakika yeter görünür, darboğaz paketlemededir.',
        'Her belgenin kodu var (D01, D02…): aday cevabını belgeye dayandırır, değerlendirici dayanağı kontrol eder.',
        'Yapay zekâ çağrısı yok, kayıt önce tarayıcıda: hesap açmadan çalışılır, aday metni bir modele gönderilmez, kullanıcı başına maliyet yoktur.',
        'İK’nın iki sorunu önyargı ve geciken geri bildirimdi: kör değerlendirme kimliği gizler; kuyruk en eskiden başlar, bekleme süresini ve hedef süre aşımını gösterir.',
        'Doğrulanmamış içerik etiketlenir: Rol Atölyesi’ndeki 187 senaryonun puan anahtarları “uzman incelemesi bekleyen taslak” olarak gösterilir.',
      ],
      en: [
        'The interface stays in Turkish: verbal items rely on Turkish grammar and the cases follow the Turkish hiring context. For English-speaking visitors there is a guide that explains each screen and one sample case that is fully in English.',
        'No single score: test performance, self-reported preferences and scenario choices are different kinds of evidence. Combining them would claim a precision the data does not have. HR also rates each criterion on a 0–3 level with a written, evidence-based note.',
        'The reference solution opens only after submission and shows defensible alternatives rather than one “right” answer. The cases test reasoning: at Koru Distribution total person-minutes look sufficient, but packing is the bottleneck.',
        'Every document has a code (D01, D02 …), so candidates tie their answers to evidence and reviewers can check it.',
        'No AI calls, and work is saved in the browser first: no account needed to start, candidate text is never sent to a model, and there is no per-user cost.',
        'HR’s two problems were bias and slow feedback: blind review hides the candidate’s identity; the queue starts with the oldest file and shows waiting time and target-time overruns.',
        'Unvalidated content is labelled: the scoring keys of the 187 scenarios in the role workshop are shown as drafts awaiting expert review.',
      ],
    },
    video: {
      src: '/video/aday-tanitim-tr.mp4',
      poster: '/video/aday-tanitim-tr.webp',
      srcEn: '/video/aday-promo-en.mp4',
      posterEn: '/video/aday-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '35 saniyede Aday Atölyesi: depo operasyon uzmanı hedefiyle günlük plan, Koru Dağıtım vakasında karar yazma, İK değerlendiricisinin ölçüt ölçüt incelemesi ve deneyim örneği.',
        en: 'Aday Atölyesi in 35 seconds, with the English guide on: a daily plan for a warehouse operations role, a decision on the Koru Distribution case, an HR review criterion by criterion and an experience example. The interface is Turkish.',
      },
      loop: {
        src: '/video/aday-dongu-tr.mp4',
        poster: '/video/aday-dongu-tr.webp',
        srcEn: '/video/aday-loop-en.mp4',
        posterEn: '/video/aday-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Aday Atölyesi kısa döngü: hazırlık planı, vaka cevabı, İK ölçütleri ve deneyim örneği',
          en: 'Aday Atölyesi short loop: preparation plan, case answer, HR criteria and an experience example',
        },
      },
    },
  },

  {
    slug: 'diyalog-atolyesi',
    caseStudy: {
      tr: { role: 'Fikir, iletişim, liderlik ve doğru soru sorma becerisini çalışabileceğim bir uygulama istememden çıktı. Ürün yönünü bilerek Claude’a bıraktım; ayrı bir uygulama olarak Aday Atölyesi’ne bağlanması, kredi azalınca bildirim gelmesi ve tekrar oynayışta ezberi önleyecek varyant sistemi benim kararlarım; kod yapay zekâ (Claude) ile yazıldı. Pilotta rapor cevabı gösterdiği için ikinci denemenin kolaylaştığını gördüm; bu yüzden her senaryoya üç farklı kök neden eklendi. Senaryo konularını kendi depo deneyimimden ve yaşadığım sorunlardan seçtim; bankacılık, e-ticaret, pazarlama ve perakende senaryoları da ekledik.' },
      en: { role: 'The idea came from wanting an app to practise communication, leadership and asking the right questions. I deliberately left the product direction to Claude; keeping it a separate app linked to Aday Atölyesi, credit alerts and a variant system against memorising replays are my decisions; the code was written with AI (Claude). In the pilot I saw that the report makes a second attempt easier because it reveals the answer, so every scenario now has three different root causes. I drew the scenario topics from my own warehouse experience and problems I have faced; banking, e-commerce, marketing and retail scenarios were added too.' },
    },
    name: 'Diyalog Atölyesi',
    category: 'ekip',
    featured: true,
    hosting: 'vps',
    env: 'session',
    url: 'https://diyalog.ysfdurak.com/',
    langParam: true, // uygulama ?lang=en okur (İngilizce sürüm)
    isaret: 'Diyalog Atölyesi',
    repo: GH + 'diyalog-atolyesi',
    tech: ['JavaScript', 'Node.js', 'Anthropic API', 'SQLite', 'MCP', 'Docker'],
    og: '/img/diyalog-atolyesi/og.jpg',
    shots: [
      { src: '/img/diyalog-atolyesi/oturum.webp', srcEn: '/img/diyalog-atolyesi/oturum-en.webp', w: 840, h: 860, alt: { tr: 'Oturum: durum, rolün ve karşındaki kişi; açık uçlu sorular gizli bilgileri tek tek açıyor, 5 soru hakkı', en: 'Session: the situation, your role and the other person; open questions unlock hidden facts one by one, 5 questions allowed' } },
      { src: '/img/diyalog-atolyesi/rapor.webp', srcEn: '/img/diyalog-atolyesi/rapor-en.webp', w: 840, h: 860, alt: { tr: 'Rapor: 100 üzerinden skor ve beş boyut (açık uçlu soru, derinleşme, varsayımsız soru, bilgi keşfi, sonuç)', en: 'Report: a score out of 100 and five dimensions (open questions, follow-through, assumption-free questions, discovery, conclusion)' } },
      { src: '/img/diyalog-atolyesi/senaryolar-depo.webp', srcEn: '/img/diyalog-atolyesi/senaryolar-en.webp', w: 840, h: 900, alt: { tr: 'Senaryolar: 166 senaryo, sektör ve alan filtreleri, öne çıkan günün senaryosu, her kartta üç farklı kök neden', en: 'Home: play the scenario of the day or a sample session; sector and area filters, three root causes behind every scenario' } },
    ],
    video: {
      src: '/video/diyalog-atolyesi-tanitim-tr.mp4',
      poster: '/video/diyalog-atolyesi-tanitim-tr.webp',
      srcEn: '/video/diyalog-atolyesi-promo-en.mp4',
      posterEn: '/video/diyalog-atolyesi-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '27 saniyede Diyalog Atölyesi: “Ekip isteksiz mi?” gibi yönlendirici bir soru yerine doğru soruyu sormak; senaryo seçimi, 5 soru hakkıyla oturum, beş boyutlu rapor ve “Şöyle sorabilirdin” önerisi. Görüntüler örnek oturumdan.',
        en: 'Diyalog Atölyesi in 28 seconds (English version): a session on the night-shift scenario, the five-dimension report and the scenario list with sector and area filters.',
      },
      loop: {
        src: '/video/diyalog-atolyesi-dongu-tr.mp4',
        poster: '/video/diyalog-atolyesi-dongu-tr.webp',
        srcEn: '/video/diyalog-atolyesi-loop-en.mp4',
        posterEn: '/video/diyalog-atolyesi-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Diyalog Atölyesi kısa döngü: senaryolar, oturum ve rapor',
          en: 'Diyalog Atölyesi short loop: scenarios, a session and the report',
        },
      },
    },
    demo: {
      tr: 'Hesap gerekmez: bir senaryo seç, 5 soru sor, kök nedeni tahmin et; raporda her soru için “şöyle sorabilirdin” önerisi gelir. Günde 3 canlı oturum hakkın var. Yapay zekâ kullanmayan “Örnek oturumu izle” her zaman açık. Konuşma metni kaydedilmez, yalnızca anonim özet tutulur.',
      en: 'No account needed: pick a scenario, ask 5 questions and guess the root cause; the report suggests a better way to ask each question. You get 3 live sessions a day, and “See a sample session” works without an AI call. Conversations are not stored, only an anonymous summary. In English, all 166 scenarios are fully translated: the character speaks English and the report is written in English.',
    },
    tr: {
      tagline: 'Yöneticilerin doğru soru sormayı çalıştığı pratik alanı: karakter bildiğini ancak doğru soruya anlatır, sorular rubrikle puanlanır.',
      problem:
        'Sorun çözerken yöneticiler çoğu zaman nedeni baştan varsayar, evet/hayır ya da suçlayan sorular sorar ve asıl bilgiye ulaşamaz. Bu beceri toplantıda değil pratikle gelişir; genel bir sohbet botuyla çalışmak da işe yaramaz, çünkü bot her şeyi anlatır ve iki deneme karşılaştırılamaz.',
      solution: [
        'Senaryo, karakter ve gizli bilgiler: her bilginin bir açılma koşulu var; evet/hayır sorusu kısa, suçlayan soru savunmacı cevap alır',
        '166 senaryo, her biri üç farklı kök nedenli (498 oturum); 8 yönetim alanı ve 5 sektör (depo ve lojistik, bankacılık, e-ticaret, pazarlama, perakende). Tekrar oynayışta oynanmamış kök neden gelir, rapor ezberlenemez; günün senaryosu sektörler arasında döner',
        '5 soru hakkı, sonunda kök neden tahmini; gizli bilgiler ve kök neden oturum bitene kadar tarayıcıya hiç gönderilmez',
        'Beş boyutlu rubrik: üç boyut kodla, iki boyut yazılı ölçüte göre modelle puanlanır; toplam skor kodla hesaplanır, her soru etiketi raporda görünür',
        'Her soru için “şöyle sorabilirdin” önerisi ve zayıf soruyu yeniden deneme',
        'Karakter ve değerlendirici ayrı model çağrıları; oturum başına en fazla 6 çağrı, ziyaretçi ve site günlük sınırı, kredi biterse kendiliğinden kapanıp açılma',
        'Aynı çekirdek iki kapıdan: web arayüzü ve anahtarla açılan MCP kapısı (Claude’un içinden oynama)',
        'Gizlilik: konuşma kaydedilmez, IP yerine tuzlu özet tutulur; gelişim grafiği tarayıcıda',
      ],
    },
    en: {
      tagline: 'A practice space where managers learn to ask the right questions: the character only tells what they know when asked the right way, and questions are scored against a rubric.',
      problem:
        'When solving problems, managers often assume the cause up front, ask yes/no or blaming questions and never reach the real information. The skill grows with practice, not in meetings, and a general chatbot does not help: it tells everything, and two attempts cannot be compared.',
      solution: [
        'Scenario, character and hidden facts: each fact has an unlock condition; a yes/no question gets a short answer, a blaming one gets a defensive one',
        '166 scenarios, each with three different root causes (498 sessions), across 8 management areas and 5 sectors (warehousing and logistics, banking, e-commerce, marketing, retail). A replay brings a root cause you have not played, so the report cannot be memorised; the scenario of the day rotates across sectors',
        '5 questions, then a root-cause guess; hidden facts and the root cause never reach the browser before the session ends',
        'Five-dimension rubric: three dimensions scored in code, two by the model against written criteria; the total is calculated in code and every question label shows in the report',
        'A “you could have asked” suggestion for every question, and a retry for weak ones',
        'Separate model calls for the character and the reviewer; at most 6 calls per session, daily visitor and site limits, automatic shutdown and recovery when credit runs out',
        'One core, two doors: the web UI and a key-protected MCP gate for playing inside Claude',
        'Privacy: conversations are not stored, a salted hash replaces the IP address; the progress chart stays in the browser',
      ],
    },
  },

  {
    slug: 'tesvik-laboratuvari',
    kurulum: {
      rehber: GH + 'tesvik-laboratuvari/blob/main/KURULUM.md',
      paketler: GH + 'tesvik-laboratuvari/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Teşvik Laboratuvarı',
    nameEn: 'Incentive Lab',
    category: 'ekip',
    hosting: 'static',
    env: 'device',
    url: 'https://tesvik.ysfdurak.com/',
    isaret: 'Teşvik Laboratuvarı',
    langParam: true,
    repo: GH + 'tesvik-laboratuvari',
    tech: ['JavaScript', 'Oyun kuramı (Nash dengesi)', 'Web Worker', 'MCP', 'Node.js'],
    og: '/img/tesvik-laboratuvari/og.jpg',
    ogEn: '/img/tesvik-laboratuvari/og-en.jpg',
    video: {
      src: '/video/tesvik-laboratuvari-tanitim-tr.mp4',
      poster: '/video/tesvik-laboratuvari-tanitim-tr.webp',
      srcEn: '/video/tesvik-laboratuvari-promo-en.mp4',
      posterEn: '/video/tesvik-laboratuvari-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Teşvik Laboratuvarı: Bir prim ya da teşvik kuralını uygulamadan önce deneyen simülatör: çalışanların kurala nasıl tepki vereceğini, kuralın nerede delindiğini ve kime yük bindiğini gösterir.',
        en: 'Incentive Lab in 28 seconds: A simulator for trying a bonus or incentive rule before you roll it out: it shows how people will respond, where the rule leaks and who ends up carrying the load.',
      },
      loop: {
        src: '/video/tesvik-laboratuvari-dongu-tr.mp4',
        poster: '/video/tesvik-laboratuvari-dongu-tr.webp',
        srcEn: '/video/tesvik-laboratuvari-loop-en.mp4',
        posterEn: '/video/tesvik-laboratuvari-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Teşvik Laboratuvarı kısa döngü: sonuç, açıklar ve kural',
          en: 'Incentive Lab short loop: result, loopholes and rule',
        },
      },
    },
    shots: [
      { src: '/img/tesvik-laboratuvari/sonuc.webp', srcEn: '/img/tesvik-laboratuvari/sonuc-en.webp', w: 1440, h: 900, alt: { tr: 'Sonuç: satır başı primle çıktı %14 artıyor ama zor işler birkaç kişiye kalıyor; zor iş payı ve eşiğe göre konum grafikleri', en: 'Result: a per-line bonus raises output by 14% but hard work piles on a few people; charts of hard-work share and position against the threshold' } },
      { src: '/img/tesvik-laboratuvari/aciklar.webp', srcEn: '/img/tesvik-laboratuvari/aciklar-en.webp', w: 1440, h: 900, alt: { tr: 'Açıklar: kolay iş kapma ve hız için özensizlik bulguları, her birinde “Öneriyi dene” düğmesi', en: 'Loopholes: easy work grabbed and care dropped for speed, each with a “Try the suggestion” button' } },
      { src: '/img/tesvik-laboratuvari/kural.webp', srcEn: '/img/tesvik-laboratuvari/kural-en.webp', w: 1440, h: 900, alt: { tr: 'Kural: bloklarla kurulan prim kuralı ve sağda kuralın düz Türkçe okunuşu', en: 'Rule: a bonus rule built from blocks, with the rule read out in plain language on the right' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, veri bilgisayarından çıkmaz. Sayfa 20 kişilik örnek bir toplama ekibi ve “Satır başı prim” kuralıyla açılır: Sonuç’ta kimin ne yaptığını, Açıklar’da kuralın nerede delindiğini gör, “Öneriyi dene” ile düzeltmeyi karşılaştır. Kendi kuralını bloklarla kurabilir, kendi haftalık dökümünü yükleyebilirsin; adlar varsayılan olarak takma adla değiştirilir.',
      en: 'No account, and your data never leaves your computer. The page opens with a sample 20-person picking team and a “Per-line bonus” rule: see who does what under Result and where the rule leaks under Loopholes, then compare a fix with “Try the suggestion”. You can build your own rule from blocks or upload your own weekly report; names are replaced with aliases by default.',
    },
    tr: {
      tagline: 'Bir prim ya da teşvik kuralını uygulamadan önce deneyen simülatör: çalışanların kurala nasıl tepki vereceğini, kuralın nerede delindiğini ve kime yük bindiğini gösterir.',
      problem:
        'Prim sistemleri iyi niyetle kurulur ama insanlar kurala değil, kuralın ödediği şeye göre çalışır: adet primi varsa kolay işler kapılır ve zor işler birkaç kişiye kalır, eşik primi varsa eşiğe ulaşan durur, ekip primi varsa bazıları geri çekilir. Bunlar genelde kural uygulandıktan aylar sonra, şikâyet ve ayrılmalarla fark edilir; geri almak da güveni sarsar.',
      solution: [
        'Kural blokları: adet, eşik, kademeli, ekip (eşit ya da katkıya göre), sıralama primi, kalite kapısı, hata kesintisi, tavan, hedef yükseltme ve denetim; kural düz Türkçe okunur',
        'Ekip: beş çalışan tipi (Hızlı, Titiz, Ortalama, Bedavacı, Yeni başlayan) ya da kendi haftalık dökümün; dökümden kişi başına hız ve hata oranı çıkarılır',
        'Her kişi, diğerlerinin davranışı sabitken kendisi için en iyi davranışı seçer (efor, özen, kolay iş seçme, yardım, hata gizleme); hesap kimse değiştirmek istemeyene kadar tekrarlanır (Nash dengesi)',
        'Sonuç tek cümleyle: çıktı, kişi başı prim, iş birimi maliyeti, gerçek hata ve zor işin kimde biriktiği; primsiz durumla karşılaştırmalı',
        'Açık bulucu: kolay iş kapma, eşikte durma, bedavacılık, hedef yükselmesin diye yavaşlama, hata gizleme, tempo tavanı (İSG) ve İş Kanunu md. 38 uyarısı; her birine “Öneriyi dene”',
        'En çok dört kuralı aynı ekip üzerinde yan yana karşılaştırma',
        'Markdown rapor, kişi tablosu (CSV) ve tarif dosyası; aynı çekirdek yerel bir MCP sunucusu olarak da çalışır',
        'Türkçe ve İngilizce arayüz; hesap tarayıcıda, ölçüm ve çerez yok',
      ],
    },
    en: {
      tagline: 'A simulator for trying a bonus or incentive rule before you roll it out: it shows how people will respond, where the rule leaks and who ends up carrying the load.',
      problem:
        'Bonus schemes are set up with good intentions, but people work to what the rule pays for, not to the rule: with a per-unit bonus the easy work gets grabbed and the hard work piles up on a few, with a threshold bonus people stop at the threshold, with a team bonus some hold back. This is usually noticed months later through complaints and resignations, and rolling the rule back damages trust.',
      solution: [
        'Rule blocks: per unit, threshold, tiered, team (equal or by contribution), ranking bonus, quality gate, error deduction, cap, rising target and audit; the rule is read out in plain language',
        'Team: five worker types (Fast, Careful, Average, Free rider, Newcomer) or your own weekly report; speed and error rate per person are taken from the report',
        'Each person picks the best behaviour for themselves while the others’ stays fixed (effort, care, picking easy work, helping, hiding errors); this repeats until nobody wants to change (Nash equilibrium)',
        'The result in one sentence: output, bonus per person, cost per unit of work, real error rate and who the hard work lands on; compared with no bonus',
        'Loophole finder: easy work grabbed, stopping at the threshold, free riding, slowing down so the target does not rise, hiding errors, a pace ceiling (safety) and a Turkish Labour Law art. 38 warning; each with “Try the suggestion”',
        'Up to four rules compared side by side on the same team',
        'Markdown report, people table (CSV) and recipe file; the same core also runs as a local MCP server',
        'English and Turkish interface; the calculation runs in the browser, no analytics or cookies',
      ],
    },
    decisions: {
      tr: [
        'Sade bir model olduğunu açıkça söyler: insanlar her zaman en iyi tepkiyi vermez (bunun için bir “akılcılık” ayarı var), davranış eğilimleri tip varsayılanlarından gelir',
        'Her sonuç doğrulanır: denge bulunduktan sonra kimsenin tek başına davranış değiştirerek kazanmadığı ayrıca kontrol edilir',
        'Döküm yüklenirken adlar varsayılan olarak takma adla (Kişi 01, 02…) değiştirilir; hukuk notları bilgi amaçlıdır, hukuki görüş değildir',
        'Sunucu yok: prim ve personel verisi hassas olduğu için hesap tarayıcıda yapılır; VPS gerekmedi',
      ],
      en: [
        'It says openly that it is a simple model: people do not always respond optimally (there is a “rationality” setting for that), and behaviour tendencies come from type defaults',
        'Every result is verified: after the equilibrium is found, it checks separately that nobody gains by changing behaviour alone',
        'When a report is uploaded, names are replaced with aliases (Person 01, 02…) by default; legal notes are for information, not legal advice',
        'No server: bonus and staff data is sensitive, so the calculation runs in the browser; no VPS was needed',
      ],
    },
  },
  {
    slug: 'termin-olasiligi',
    name: 'Termin Olasılığı',
    nameEn: 'Deadline Odds',
    category: 'ekip',
    hosting: 'static', // hesap tarayıcıda; sunucu yalnız sayfayı ve MCP'yi sunar
    env: 'device',
    url: 'https://termin.ysfdurak.com/',
    langParam: true, // uygulama ?lang=tr|en okur (src/web/i18n.js → dilBul)
    isaret: 'Termin Olasılığı',
    health: '/healthz',
    repo: GH + 'termin-olasiligi',
    guides: [{ title: 'Monte Carlo ile proje süresi tahmini', url: '/tr/rehber/monte-carlo-proje-suresi-tahmini/' }],
    tech: ['TypeScript', 'React', 'Vite', 'Monte Carlo', 'PERT', 'MCP Apps', 'Node.js', 'Docker'],
    og: '/img/termin-olasiligi/og.jpg',
    ogEn: '/img/termin-olasiligi/og-en.jpg',
    video: {
      src: '/video/termin-olasiligi-tanitim-tr.mp4',
      poster: '/video/termin-olasiligi-tanitim-tr.webp',
      srcEn: '/video/termin-olasiligi-promo-en.mp4',
      posterEn: '/video/termin-olasiligi-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Termin Olasılığı: Proje bitiş tarihini tek bir tarih yerine olasılıkla veren araç: “%50 ihtimalle 28 Ocak, %85 ihtimalle 2 Şubat”, söz verilen tarihin tutma olasılığı ve termini en çok oynatan işler.',
        en: 'Deadline Odds in 28 seconds: A tool that gives a project’s finish date as odds rather than a single date: “50% by 28 January, 85% by 2 February”, the chance of meeting the committed date and the tasks that move it most.',
      },
      loop: {
        src: '/video/termin-olasiligi-dongu-tr.mp4',
        poster: '/video/termin-olasiligi-dongu-tr.webp',
        srcEn: '/video/termin-olasiligi-loop-en.mp4',
        posterEn: '/video/termin-olasiligi-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Termin Olasılığı kısa döngü: sonuç, nasıl hesaplandı ve i̇şler',
          en: 'Deadline Odds short loop: result, how it is calculated and tasks',
        },
      },
    },
    shots: [
      { src: '/img/termin-olasiligi/sonuc.webp', srcEn: '/img/termin-olasiligi/sonuc-en.webp', w: 1440, h: 900, alt: { tr: 'Sonuç: plan tarihinin tutma olasılığı %14; %50, %85 ve %95 tarihleri, yöneticiye tek cümle ve bitiş olasılığı eğrisi', en: 'Result: a 14% chance of meeting the committed date; the 50%, 85% and 95% dates, a one-sentence summary for management and the finish probability curve' } },
      { src: '/img/termin-olasiligi/nasil.webp', srcEn: '/img/termin-olasiligi/nasil-en.webp', w: 1440, h: 900, alt: { tr: 'Nasıl hesaplandı: PERT formülü bu projenin sayılarıyla ve simülasyonun ilk turu (çekilen süreler, başlama ve bitiş)', en: 'How it is calculated: the PERT formula with this project’s numbers and the first simulation run (drawn durations, start and finish)' } },
      { src: '/img/termin-olasiligi/isler.webp', srcEn: '/img/termin-olasiligi/isler-en.webp', w: 1440, h: 900, alt: { tr: 'İşler: her işin iyimser, olası ve kötümser tahmini, öncülleri, sorumlusu ve durumu; anlık doğrulama', en: 'Tasks: each task’s optimistic, most likely and pessimistic estimates, predecessors, owner and status; live validation' } },
    ],
    mcp: {
      url: 'https://termin.ysfdurak.com/mcp',
      tools: 6,
      lead: {
        tr: "Termin Olasılığı bir MCP sunucusu da sunar. Claude'a bağladığında örnek projelerin bitiş olasılığını sorabilir, termini en çok oynatan işleri görebilir ve senaryo deneyebilirsin; destekleyen istemcide olasılık eğrisi sohbetin içinde açılır. Giriş gerekmez, proje bilgisi saklanmaz.",
        en: 'Deadline Odds also runs an MCP server. Connect it to Claude to ask for the chance of finishing a sample project on time, see which tasks move the deadline and try what-if scenarios; in supporting clients the probability curve opens inside the chat. No sign-in is needed and project data is not stored.',
      },
      steps: {
        tr: 'Claude → Ayarlar → Bağlayıcılar → Özel bağlayıcı ekle|Ad: Termin Olasılığı, adres: aşağıdaki MCP adresi|Bağlan (giriş ya da izin ekranı yok)|Yeni sohbette bir örnek dene',
        en: 'Claude → Settings → Connectors → Add custom connector|Name: Deadline Odds, URL: the MCP address below|Connect (no sign-in or consent screen)|Try an example in a new chat',
      },
      gorsel: false, // Termin'in Claude içi ekran görüntüsü yok; uygulama görüntüsü MCP kutusunda yanıltıcı
      prompts: {
        tr: ['Hangi örnek projeler var?', 'İade süreci projesi 22 Ocak’a yetişir mi?', 'Termini en çok hangi iş oynatıyor?'],
        en: ['Which sample projects are there?', 'Will the returns process project make 22 January?', 'Which task moves the deadline most?'],
      },
    },
    demo: {
      tr: 'Hesap gerekmez. Üç hazır örnekten birini aç: plan tarihinin tutma olasılığını, %50, %85 ve %95 tarihlerini ve termini en çok oynatan işleri gör; Senaryo’da bir işin tahminini değiştirip farkı karşılaştır. Kendi projeni sıfırdan kurabilir ya da Excel/CSV yükleyebilirsin; dosya tarayıcıda okunur, projeler yalnız o tarayıcıda saklanır.',
      en: 'No account needed. Open one of the three samples: see the chance of meeting the committed date, the 50%, 85% and 95% dates and the tasks that move the deadline most; change a task’s estimate under What-if and compare. You can build your own project from scratch or upload Excel/CSV; the file is read in the browser and projects are kept only in that browser.',
    },
    tr: {
      tagline: 'Proje bitiş tarihini tek bir tarih yerine olasılıkla veren araç: “%50 ihtimalle 28 Ocak, %85 ihtimalle 2 Şubat”, söz verilen tarihin tutma olasılığı ve termini en çok oynatan işler.',
      problem:
        'Planlar çoğu zaman en olası süreler toplanarak yapılır ve neredeyse hiç tutmaz. Bu yöntem belirsizliği yok sayar ve paralel işlerin birleştiği noktalarda gecikmeyi sistematik olarak düşük gösterir. Uygulamadaki 5 işlik yöntem örneğinde en olası sürelerle yapılan 22 günlük plan yalnızca %18 ihtimalle tutar; klasik PERT de tek kritik yola baktığı için iyimser kalır.',
      solution: [
        'Her işin iyimser, olası ve kötümser tahmini; proje Monte Carlo yöntemiyle 10.000 kez simüle edilir (hesap tarayıcıda, Web Worker’da)',
        'Sonuç: plan tarihinin tutma olasılığı, %50, %85 ve %95 tarihleri, olasılık eğrisi ve yöneticiye kopyalanacak tek cümle',
        'Termini en çok oynatan işler (duyarlılık ve kritiklik); klasik hesaplarla kıyas ve biten işlerde tahmin sapması',
        'Senaryo: bir ya da birkaç işin tahminini değiştir; iki hesap aynı rastgele sayılarla yapılır, fark yalnız değişiklikten gelir',
        'Sürmekte olan projeler: biten işe gerçek süre, veri tarihi; iş ağı çizimi ve anlık doğrulama (döngü, bilinmeyen öncül, aynı sorumluya çakışan işler)',
        '“Nasıl hesaplandı?”: PERT formülü bu projenin sayılarıyla ve simülasyonun ilk turu; kara kutu yok',
        'Excel/CSV içe aktarma (Türkçe ve İngilizce başlıklar, Pusula dışa aktarması) ve Excel, CSV, PDF çıktısı',
        'Aynı çekirdek açık bir MCP sunucusu olarak da çalışır; Claude’da sonuç etkileşimli olasılık eğrisiyle açılır (MCP Apps)',
        'Türkçe ve İngilizce arayüz',
      ],
    },
    en: {
      tagline: 'A tool that gives a project’s finish date as odds rather than a single date: “50% by 28 January, 85% by 2 February”, the chance of meeting the committed date and the tasks that move it most.',
      problem:
        'Plans are usually made by adding up the most likely durations, and they almost never hold. This ignores uncertainty and systematically understates delay where parallel tasks merge. In the app’s 5-task method example, the 22-day plan built from most likely durations holds only 18% of the time; classic PERT also stays optimistic because it looks at a single critical path.',
      solution: [
        'Optimistic, most likely and pessimistic estimates for each task; the project is simulated 10,000 times with Monte Carlo (in the browser, in a Web Worker)',
        'Result: the chance of meeting the committed date, the 50%, 85% and 95% dates, the probability curve and one sentence to copy for management',
        'The tasks that move the deadline most (sensitivity and criticality); a comparison with classic methods and estimate error on finished tasks',
        'What-if: change the estimate of one or more tasks; both runs use the same random numbers, so the difference comes only from the change',
        'Projects in progress: actual durations for finished tasks and a status date; a task network drawing and live validation (cycles, unknown predecessors, clashing tasks for the same owner)',
        '“How is it calculated?”: the PERT formula with this project’s numbers and the first simulation run; no black box',
        'Excel/CSV import (Turkish and English headers, Pusula exports) and Excel, CSV and PDF output',
        'The same core runs as an open MCP server; in Claude the result opens as an interactive probability curve (MCP Apps)',
        'English and Turkish interface',
      ],
    },
    decisions: {
      tr: [
        'Tek tarih yerine olasılık: “ne zaman biter?” sorusunun dürüst cevabı bir aralıktır; yöneticiye söylenecek tarih olarak %85 önerilir',
        'Web ve MCP aynı çekirdeği aynı tohumla çağırır; bu yüzden aynı projede aynı sonucu verir',
        'Proje ve dosya sunucuya gitmez: dosya tarayıcıda okunur, projeler o tarayıcıda saklanır; MCP sunucusu durumsuzdur ve bütün araçları salt okunurdur',
        'Sunucu yalnız MCP için gerekli olduğu için kendi sunucumda (VPS) küçük bir konteynerde çalışır; hesap yine tarayıcıda yapılır',
      ],
      en: [
        'Odds instead of one date: the honest answer to “when will it finish?” is a range; 85% is suggested as the date to tell management',
        'The web app and MCP call the same core with the same seed, so they give the same result for the same project',
        'Projects and files never go to the server: the file is read in the browser and projects stay in that browser; the MCP server is stateless and all its tools are read-only',
        'A server is needed only for MCP, so it runs in a small container on my own server (VPS); the calculation itself still runs in the browser',
      ],
    },
  },
  // ── Veri ve raporlama ────────────────────────────────────────────
  {
    slug: 'sirdas-veri-maskeleme',
    kurulum: {
      rehber: GH + 'sirdas/blob/main/KURULUM.md',
      paketler: GH + 'sirdas/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Sırdaş – Veri Maskeleme',
    nameEn: 'Sırdaş – Data Masking',
    category: 'veri',
    hosting: 'static',
    env: 'device',
    url: 'https://sirdas.ysfdurak.com/',
    isaret: 'Sırdaş',
    langParam: true,
    repo: GH + 'sirdas',
    tech: ['JavaScript', 'Web Worker', 'SheetJS', 'ExcelJS', 'Office.js', 'MCP', 'Node.js'],
    og: '/img/sirdas/og.jpg',
    ogEn: '/img/sirdas/og-en.jpg',
    video: {
      src: '/video/sirdas-tanitim-tr.mp4',
      poster: '/video/sirdas-tanitim-tr.webp',
      srcEn: '/video/sirdas-promo-en.mp4',
      posterEn: '/video/sirdas-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '30 saniyede Sırdaş: sütun seçilince değerler etiketlenir, maliyet ölçeklenir, tarihler kayar; göndermeden kontrol, anahtar defteri ve yanıtın geri açılması. Görüntüler uygulamanın örnek tablosundan.',
        en: 'Sırdaş in 30 seconds: pick columns and values get labels, costs are scaled and dates shifted; then the pre-send check, the key ledger and unmasking the answer. Footage uses the app’s sample table.',
      },
      loop: {
        src: '/video/sirdas-dongu-tr.mp4',
        poster: '/video/sirdas-dongu-tr.webp',
        srcEn: '/video/sirdas-loop-en.mp4',
        posterEn: '/video/sirdas-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Sırdaş kısa döngü: sütun seçimi, göndermeden kontrol ve yanıtın geri açılması',
          en: 'Sırdaş short loop: picking columns, the pre-send check and unmasking the answer',
        },
      },
    },
    shots: [
      { src: '/img/sirdas/tablo.webp', srcEn: '/img/sirdas/tablo-en.webp', w: 1440, h: 900, alt: { tr: 'Tablo: Operasyon ve Sorumlu sütunları etiketlenmiş, maliyet gizli katsayıyla ölçeklenmiş, tarihler tam hafta kaydırılmış; not hücresinde geçen operasyon adı da gizlenmiş', en: 'Table: Operation and Owner columns tagged, cost scaled by a hidden factor, dates shifted by whole weeks; the project name inside a note is hidden too' } },
      { src: '/img/sirdas/kontrol.webp', srcEn: '/img/sirdas/kontrol-en.webp', w: 1440, h: 900, alt: { tr: 'Göndermeden kontrol: gidecek satır ve hücre sayısı, gizlenen değerler, ölçeklenen sayılar ve açık kalan gizli değer uyarısı', en: 'Check before you send: rows and cells to be sent, hidden values, scaled numbers and the warning for hidden values left visible' } },
      { src: '/img/sirdas/alanlar.webp', srcEn: '/img/sirdas/alanlar-en.webp', w: 1440, h: 900, alt: { tr: 'Alanlar: JSON kayıtlarında alan yoluyla seçim; yapı aynen kalıyor, tutar ölçekleniyor, tarih kaydırılıyor', en: 'Fields: pick JSON fields by path; the structure stays the same, the cost is scaled and the date shifted' } },
      { src: '/img/sirdas/word.webp', srcEn: '/img/sirdas/word-en.webp', w: 1440, h: 900, alt: { tr: 'Word belgesi: seçilen ifadeler belgenin her yerinde gizleniyor, belge biçimiyle indiriliyor', en: 'Word document: chosen phrases are hidden everywhere in the document, which downloads with its formatting' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, veri bilgisayarından çıkmaz. Sayfa örnek bir operasyon tablosuyla açılır: sütun harfine tıklayıp gizle, “Göndermeden kontrol et” bölümünde ne gideceğini gör, aşağıdaki örnek yanıtta etiketlerin, ölçeklenen tutarların ve kaydırılan tarihlerin geri açıldığını izle. Kendi Excel, Word, PowerPoint, JSON, XML ya da PDF dosyanı da açabilirsin.',
      en: 'No account, and your data never leaves your computer. The page opens with a sample operations table: click a column letter to hide it, see what will be sent under “Check before you send”, and watch the sample answer below get its labels, scaled costs and shifted dates put back. You can also open your own Excel, Word, PowerPoint, JSON, XML or PDF file.',
    },
    tr: {
      tagline: 'Excel, Word, PowerPoint, JSON, XML ya da PDF’teki seçtiğin değerleri yapay zekâya göndermeden maskeleyen, yanıtı geri açan araç; veri bilgisayardan çıkmaz.',
      problem:
        'Yapay zekâya bir tablo ya da rapor verip analiz istemek hızlı, ama içinde operasyon adları, müşteri kodları, maliyetler ve kişiler var. Elle silmek hem zaman alıyor hem de analizi bozuyor: adı silinen satırlar birbirine karışıyor, silinen sayılarla hesap yapılamıyor. Hassas olan her zaman kişisel veri de değil; bir operasyonun adı ya da maliyeti de dışarı çıkmamalı.',
      solution: [
        'Gizleneceğini kullanıcı seçer: sütun, satır, hücre ya da alan. Aynı değer her yerde ve her mesajda aynı etiketi alır ([OPERASYON_1]), böylece yapay zekâ ilişkileri takip edebilir',
        'Sayılar gizli bir katsayıyla ölçeklenir: toplam, ortalama ve oranlar doğru kalır, yanıttaki sonuçlar geri çevrilir. Tarihler tam hafta kayar; süreler ve haftanın günü korunur',
        'Sütun çıkarma, aralığa çevirme (“400 bin–500 bin”) ve kendi gruplama eşlemen',
        'Göndermeden kontrol: açık kalan gizli değer, adı değer ele veren etiket, seçim yapılmamış ve gizli sayfalar',
        'Biçimi koruyan Excel çıktısı; formül, not, açılır liste, tablo tanımı ve belge özellikleri temizlenir',
        'Word ve PowerPoint biçimiyle: gövde, tablo, üst bilgi, dipnot, konuşmacı notu ve grafik etiketleri; parçalara bölünmüş değerler de yakalanır',
        'JSON ve XML’de alan yoluyla seçim; PDF’ten metin çıkarma',
        'Şablonlar: seçimi başlık adıyla kaydet, her hafta aynı rapora tek tıkla uygula',
        'Parolayla şifreli anahtar dosyası (PBKDF2 + AES-GCM); ertesi gün aynı etiketlerle devam',
        'Üç yüz, tek çekirdek: tarayıcı sürümü, Excel eklentisi ve yapay zekâ asistanları için yerel MCP sunucusu. MCP’de asistan yalnızca maskeli veriyi görür',
        'Büyük tablolar arka planda işlenir; 40.000 satır yaklaşık 1 saniyede maskelenir',
        'Türkçe ve İngilizce arayüz; internet olmadan da çalışır',
      ],
    },
    en: {
      tagline: 'A tool that masks the values you choose in Excel, Word, PowerPoint, JSON, XML or PDF before they reach an AI, and unmasks the answer; your data never leaves your computer.',
      problem:
        'Handing a table or report to an AI for analysis is fast, but it carries operation names, customer codes, costs and people. Deleting them by hand takes time and breaks the analysis: rows without names get mixed up, and removed numbers cannot be calculated with. What is sensitive is not always personal data; an operation’s name or cost should not leave the company either.',
      solution: [
        'You choose what to hide: column, row, cell or field. The same value gets the same label everywhere and in every message ([OPERATION_1]), so the AI can still follow relationships',
        'Numbers are scaled by a hidden factor: totals, averages and ratios stay right, and results in the answer are converted back. Dates move by whole weeks; durations and weekdays are kept',
        'Remove columns, convert numbers to ranges (“400k–500k”) or apply your own grouping',
        'Check before you send: hidden values left visible, labels that give a value away, sheets with nothing hidden and hidden sheets',
        'Excel output keeps its formatting; formulas, notes, drop-down lists, table definitions and document properties are cleaned',
        'Word and PowerPoint with their formatting: body, tables, headers, footnotes, speaker notes and chart labels; values split across formatting runs are caught too',
        'JSON and XML masked by field path; text extracted from PDF',
        'Templates: save a selection by header name and apply it to the same weekly report with one click',
        'Password-encrypted key file (PBKDF2 + AES-GCM) to continue with the same labels the next day',
        'Three front ends, one core: the browser app, an Excel add-in and a local MCP server for AI assistants; through MCP the assistant only ever sees masked data',
        'Large tables are processed in the background; 40,000 rows are masked in about a second',
        'English and Turkish interface; also works offline',
      ],
    },
    decisions: {
      tr: [
        'Yapay zekâya kendisi göndermez: gönderen kullanıcıdır. Araç bir yapay zekâya bağlansaydı “veri bilgisayardan çıkmaz” sözü bozulurdu',
        'Sahte gerçekçi değer yerine köşeli parantezli etiket: yapay zekâ “Ayla Kurt”u gerçek sanıp değiştirebilir, [AD_1] ise yanıtta her zaman geri bulunur',
        'Sayıyı etiketlemek yerine ölçeklemek: [MALIYET_1] ile toplama yapılamaz; aynı katsayıyla çarpılan sayılarla yapılır. Sınırı açıkça yazılı: tek bir gerçek değeri bilen katsayıyı bulabilir, hassas rakam için aralık ya da çıkarma önerilir',
        'Tarih kaydırma tam hafta: depo ve operasyon verisinde pazartesi yükü önemli; rastgele gün sayısı haftanın gününü bozardı',
        'Excel çıktısında formül yok: bir formül gizli hücreye başvurarak ya da içindeki sabit metinle değeri ele verebilir',
        'Sunucu yok: her şey tarayıcıda ve yerelde çalışıyor; güvenin temeli bu. Bu yüzden VPS gerekmedi',
      ],
      en: [
        'It never sends data to an AI itself; the user does. If the tool connected to an AI, “your data never leaves your computer” would no longer hold',
        'Bracketed labels instead of realistic fake values: an AI may take “Ayla Kurt” for real and change it, while [NAME_1] can always be found again in the answer',
        'Scaling numbers instead of tagging them: you cannot add up [COST_1], but you can add numbers multiplied by the same factor. The limit is stated openly: someone who knows one real value can work out the factor, so ranges or removal are suggested for very sensitive figures',
        'Dates move by whole weeks: in warehouse and operations data the Monday peak matters, and a random number of days would change the weekday',
        'No formulas in the Excel output: a formula can give a value away through a reference to a hidden cell or a literal inside it',
        'No server: everything runs in the browser or locally, which is what the trust rests on; so no VPS was needed',
      ],
    },
    caseStudy: {
      tr: { role: 'Problemi ve kapsamı ben tanımladım: kişisel olmayan ama hassas operasyon verisini de seçerek gizleyebilmek. Biçim sırası, sınırlar ve hangi kararın neden alındığı benden; kod yapay zekâ (Claude) ile yazıldı. İlk sürüm bir claude.ai sayfası olarak başladı, sonra şablonlar, sayı ve tarih koruma, Office biçimleri, Excel eklentisi ve MCP eklendi.' },
      en: { role: 'I defined the problem and scope: being able to hide operational data that is sensitive without being personal. The order of formats, the limits and the reasons behind each decision are mine; the code was written with AI (Claude). The first version started as a claude.ai page; templates, number and date protection, Office formats, the Excel add-in and MCP came after.' },
    },
  },
  {
    slug: 'kiyas',
    kurulum: {
      rehber: GH + 'kiyas/blob/main/KURULUM.md',
      paketler: GH + 'kiyas/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Kıyas',
    category: 'veri',
    hosting: 'static',
    env: 'device',
    url: 'https://kiyas.ysfdurak.com/',
    isaret: 'Kıyas',
    langParam: true,
    repo: GH + 'kiyas',
    tech: ['JavaScript', 'Web Worker', 'JSZip', 'OOXML', 'MCP', 'Node.js'],
    og: '/img/kiyas/og.jpg',
    ogEn: '/img/kiyas/og-en.jpg',
    video: {
      src: '/video/kiyas-tanitim-tr.mp4',
      poster: '/video/kiyas-tanitim-tr.webp',
      srcEn: '/video/kiyas-promo-en.mp4',
      posterEn: '/video/kiyas-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Kıyas: Aynı raporun iki sürümünü satırları anahtara göre eşleştirerek karşılaştıran ve “toplam neden tutmuyor?” sorusunu tek cümleyle cevaplayan araç; dosyalar bilgisayardan çıkmaz.',
        en: 'Kıyas in 28 seconds: A tool that compares two versions of the same report by matching rows on a key and answers “why doesn’t the total add up?” in one sentence; files never leave your computer.',
      },
      loop: {
        src: '/video/kiyas-dongu-tr.mp4',
        poster: '/video/kiyas-dongu-tr.webp',
        srcEn: '/video/kiyas-loop-en.mp4',
        posterEn: '/video/kiyas-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Kıyas kısa döngü: özet, değişenler ve karşılaştırma ayarı',
          en: 'Kıyas short loop: summary, changed rows and comparison settings',
        },
      },
    },
    shots: [
      { src: '/img/kiyas/ozet.webp', srcEn: '/img/kiyas/ozet-en.webp', w: 1440, h: 900, alt: { tr: 'Özet: toplam 6.183.810’dan 6.793.120’ye çıkmış; farkın 652.480’i 3 yeni satırdan, 94.910’u 12 değişiklikten, −138.080’i kalkan 2 satırdan; toplam köprüsü grafiği', en: 'Summary: the total rose from 6,183,810 to 6,793,120; 652,480 of the difference comes from 3 new rows, 94,910 from 12 changes and −138,080 from 2 removed rows; total bridge chart' } },
      { src: '/img/kiyas/degisenler.webp', srcEn: '/img/kiyas/degisenler-en.webp', w: 1440, h: 900, alt: { tr: 'Değişenler: her satırda eski ve yeni değer, fark ve değişen sütun', en: 'Changed rows: the old and new value, the difference and the changed column for each row' } },
      { src: '/img/kiyas/ayar.webp', srcEn: '/img/kiyas/ayar-en.webp', w: 1440, h: 900, alt: { tr: 'Karşılaştırma ayarı: önerilen anahtar, eski ve yeni sütun eşleştirmesi (Tutar → Tutar (TL), %77 benzer), tolerans ve kaydedilebilir ayar', en: 'Comparison settings: the suggested key, old and new column mapping (Amount → Amount (TRY), 77% similar), tolerance and a settings file to save' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, dosyaların bilgisayarından çıkmaz. Sayfa örnek iki depo maliyet raporuyla (Şubat ve Mart) açılır: toplamın neden değiştiğini tek cümlede ve köprü grafiğinde gör, değişen satırlara bak, “Farklar Excel’ini indir” ile sonucu al. Kendi iki Excel ya da CSV dosyanı da bırakabilirsin.',
      en: 'No account, and your files never leave your computer. The page opens with two sample warehouse cost reports (February and March): see why the total changed in one sentence and in the bridge chart, look at the changed rows and get the result with “Download the differences (Excel)”. You can also drop your own two Excel or CSV files.',
    },
    tr: {
      tagline: 'Aynı raporun iki sürümünü satırları anahtara göre eşleştirerek karşılaştıran ve “toplam neden tutmuyor?” sorusunu tek cümleyle cevaplayan araç; dosyalar bilgisayardan çıkmaz.',
      problem:
        'Aylık raporlarda en sık sorulan soru “geçen aya göre toplam neden değişti?” sorusudur. Cevap için iki dosya yan yana açılır, düşeyara ya da koşullu biçimle satırlar elle eşleştirilir; araya bir satır girince altındaki her şey değişmiş görünür, yeniden adlandırılmış bir sütun eşleşmez, “Genel Toplam” satırı hesaba karışır. Her ay aynı iş baştan yapılır.',
      solution: [
        'Satırlar hücre hücre değil anahtara göre eşleşir; satır sırası önemli değil',
        'Anahtarı kendisi önerir: iki dosyada da satırı benzersiz kılan en kısa sütun kombinasyonu; yinelenen anahtar varsa açıkça söyler',
        'Yeniden adlandırılmış sütunu (“Tutar” → “Tutar (TL)”) ad ve değer benzerliğiyle bulur',
        'Toplam köprüsü: eski toplam + yeni satırlar ± değişen satırlar − kalkan satırlar = yeni toplam; her zaman kapanır, istenirse bir sütuna göre dağıtılır',
        'Gerçek rapor dosyaları: üstteki başlık ve boş satırlar atlanır, toplam satırı ayrılır, Türkçe sayı ve tarih biçimleri anlaşılır',
        'Farklar Excel’i: Özet, Değişenler (değişen hücre sarı), Eklenenler, Kalkanlar; formül yazılmaz',
        'Aylar ekranı: en az dört ayın raporu birlikte verilir; her kalem kendi geçmişiyle karşılaştırılır, birden sıçrayanlar öne çıkar, zaten düzenli artanlar listeye girmez',
        'Karşılaştırma ayarı kaydedilir; gelecek ay aynı ayarla iki dosya bırakmak yeter',
        'Aynı çekirdek yerel bir MCP sunucusu olarak da çalışır: Claude’a “Şubat ve Mart raporlarını karşılaştır, toplam neden arttı?” diye sorulabilir',
        'Türkçe ve İngilizce arayüz; sunucu yok, karşılaştırma tarayıcıda',
      ],
    },
    en: {
      tagline: 'A tool that compares two versions of the same report by matching rows on a key and answers “why doesn’t the total add up?” in one sentence; files never leave your computer.',
      problem:
        'The most common question about a monthly report is “why did the total change from last month?” To answer it, the two files are opened side by side and rows are matched by hand with lookups or conditional formatting; one inserted row makes everything below it look changed, a renamed column does not match and the “Grand Total” row gets counted. The same work is redone every month.',
      solution: [
        'Rows are matched on a key, not cell by cell; row order does not matter',
        'It suggests the key itself: the shortest column combination that makes rows unique in both files, and says so openly if a key is duplicated',
        'It finds renamed columns (“Amount” → “Amount (TRY)”) by name and value similarity',
        'Total bridge: old total + new rows ± changed rows − removed rows = new total; it always closes and can be broken down by a column',
        'Real report files: header blocks and blank rows on top are skipped, the total row is set aside, Turkish number and date formats are understood',
        'Differences workbook: Summary, Changed (changed cell in yellow), Added, Removed; no formulas are written',
        'Months screen: add four or more monthly reports; each item is compared with its own history, sudden jumps come first and items that rise steadily stay off the list',
        'The comparison settings are saved; next month, drop the two files with the same settings',
        'The same core runs as a local MCP server: you can ask Claude “compare the February and March reports, why did the total rise?”',
        'English and Turkish interface; no server, the comparison runs in the browser',
      ],
    },
    decisions: {
      tr: [
        'Hücre hücre (konuma göre) değil anahtara göre: Microsoft’un Spreadsheet Compare aracı konuma bakar ve araya giren tek satır her şeyi “değişti” gösterir',
        'Toplam köprüsü her zaman kapanır: fark açıklanamıyorsa nedeni (yinelenen anahtar, toplam satırı) ayrıca söylenir',
        'Farklar Excel’inde metinler metin hücresi olarak yazılır; “=” ile başlayan bir değer formül olarak çalışmaz',
        'Sunucu yok: maliyet ve satış raporları hassas olduğu için karşılaştırma tarayıcıda yapılır; VPS gerekmedi',
      ],
      en: [
        'By key, not cell by cell (by position): Microsoft’s Spreadsheet Compare looks at position, so a single inserted row makes everything look “changed”',
        'The total bridge always closes: when a difference cannot be explained, the reason (a duplicated key, a total row) is stated separately',
        'In the differences workbook, text is written as text cells; a value starting with “=” never runs as a formula',
        'No server: cost and sales reports are sensitive, so the comparison runs in the browser; no VPS was needed',
      ],
    },
  },
  {
    slug: 'sorgu-haritasi',
    kurulum: {
      rehber: GH + 'sorgu-haritasi/blob/main/docs/KURULUM.md',
      paketler: GH + 'sorgu-haritasi/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Sorgu Haritası',
    nameEn: 'Query Map',
    category: 'veri',
    hosting: 'static',
    env: 'device',
    url: 'https://sorgu-haritasi.ysfdurak.com/',
    isaret: 'Sorgu Haritası',
    langParam: true,
    repo: GH + 'sorgu-haritasi',
    tech: ['JavaScript', 'SQL ayrıştırıcı', 'SVG', 'Web Worker', 'MCP', 'Node.js'],
    caseStudy: {
      tr: { results: [
        { value: '103/103', label: 'TPC-DS sorgusunda tablo soyu bağımsız bir ayrıştırıcıyla (sqlglot) aynı' },
        { value: '12/12', label: 'Power BI dosyasında kullanılmayan ölçü ve sütun listesi Measure Sieve ile aynı (Microsoft\'un 7 .pbix örneği dahil)' },
        { value: '395', label: 'herkese açık gerçek SQL dosyası (7.336 ifade) çökmeden okundu' },
        { value: String(testSayisi('sorgu-haritasi')), label: 'otomatik test her gönderimde; biri kırılırsa yayın durur' },
      ] },
      en: { results: [
        { value: '103/103', label: 'TPC-DS queries with table lineage identical to an independent parser (sqlglot)' },
        { value: '12/12', label: 'Power BI files with the same unused measure and column list as Measure Sieve (Microsoft\'s 7 .pbix samples included)' },
        { value: '395', label: 'public real-world SQL files (7,336 statements) read without a crash' },
        { value: String(testSayisi('sorgu-haritasi')), label: 'automated tests on every push; if one breaks, the release stops' },
      ] },
    },
    method: { tr: '/tr/projeler/sorgu-haritasi/yontem-ve-gizlilik/', en: '/en/projects/sorgu-haritasi/method-and-privacy/' },
    og: '/img/sorgu-haritasi/og.jpg',
    ogEn: '/img/sorgu-haritasi/og-en.jpg',
    video: {
      src: '/video/sorgu-haritasi-tanitim-tr.mp4',
      poster: '/video/sorgu-haritasi-tanitim-tr.webp',
      srcEn: '/video/sorgu-haritasi-promo-en.mp4',
      posterEn: '/video/sorgu-haritasi-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Sorgu Haritası: SQL\'den Power BI raporuna. Sorgunun haritası, satır kaybettiren kalıplar, klasör taraması, bir değişikliğin hangi dosya, ölçü ve görseli etkileyeceği ve .pbix modelindeki kullanılmayan ölçüler.',
        en: 'Query Map in 28 seconds: from SQL to the Power BI report. The query map, patterns that drop rows, folder scan, which files, measures and visuals a change affects, and unused measures in a .pbix model.',
      },
      loop: {
        src: '/video/sorgu-haritasi-dongu-tr.mp4',
        poster: '/video/sorgu-haritasi-dongu-tr.webp',
        srcEn: '/video/sorgu-haritasi-loop-en.mp4',
        posterEn: '/video/sorgu-haritasi-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Sorgu Haritası kısa döngü: sorgu haritası, değişiklik etkisi ve akış haritası, Power BI kullanılmayan ölçüleri',
          en: 'Query Map short loop: query map, change impact and flow map, Power BI unused measures',
        },
      },
    },
    shots: [
      { src: '/img/sorgu-haritasi/harita.webp', srcEn: '/img/sorgu-haritasi/harita-en.webp', w: 1440, h: 900, alt: { tr: 'Harita: 6 kaynak tablo, 4 CTE ve sonuç; kenarlarda join türü, kutularda bulgu sayısı', en: 'Map: 6 source tables, 4 CTEs and the result; join types on the edges, finding counts on the boxes' } },
      { src: '/img/sorgu-haritasi/koken.webp', srcEn: '/img/sorgu-haritasi/koken-en.webp', w: 1440, h: 900, alt: { tr: 'Sütun kökeni: her çıktı sütununun kaynak sütunlara kadar adım adım zinciri', en: 'Column lineage: each output column traced step by step back to its source columns' } },
      { src: '/img/sorgu-haritasi/riskler.webp', srcEn: '/img/sorgu-haritasi/riskler-en.webp', w: 1440, h: 900, alt: { tr: 'Riskler: WHERE yüzünden INNER JOIN’e dönen LEFT JOIN, NOLOCK, YEAR() ile indeks kullanamayan filtre; her bulguda neden ve öneri', en: 'Risks: a LEFT JOIN turned into an INNER JOIN by WHERE, NOLOCK and a YEAR() filter that cannot use an index; each finding with a reason and a suggestion' } },
      { src: '/img/sorgu-haritasi/akis.webp', srcEn: '/img/sorgu-haritasi/akis-en.webp', w: 1440, h: 900, alt: { tr: 'Değişiklik etkisi: rapor.v_verimlilik değişirse yazan ve okuyan dosyalar, akış haritası, etkilenen Power BI ölçüleri ve rapor görselleri', en: 'Change impact: if rapor.v_verimlilik changes, the files that write and read it, the flow map, and the affected Power BI measures and report visuals' } },
      { src: '/img/sorgu-haritasi/powerbi.webp', srcEn: '/img/sorgu-haritasi/powerbi-en.webp', w: 1440, h: 900, alt: { tr: 'Power BI: kullanılmayan ölçüler (zincir etiketiyle), Measure Sieve bağlantısı ve bir ölçünün etkilediği görseller', en: 'Power BI: unused measures (with the chain label), the Measure Sieve link and the visuals a measure affects' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, sorgu bilgisayarından çıkmaz. Sayfa devralınmış örnek bir depo performans sorgusuyla açılır: haritada tabloların nasıl bağlandığını, Sütun kökeni’nde her sütunun nereden geldiğini, Riskler’de satır kaybettirebilecek kalıpları gör. Kendi sorgunu yapıştırabilir, .sql ya da .pbix dosyası seçebilir veya “Klasör tara” ile bütün bir klasörü (SQL, dbt, Power BI) verebilirsin; veritabanına bağlanılmaz.',
      en: 'No account, and your query never leaves your computer. The page opens with an inherited sample warehouse performance query: see how the tables connect on the map, where each column comes from under Column lineage and the patterns that may lose rows under Risks. You can paste your own query, choose a .sql or .pbix file, or give a whole folder (SQL, dbt, Power BI) with “Scan a folder”; nothing connects to a database.',
    },
    tr: {
      tagline: 'Uzun bir SQL sorgusunu çalıştırmadan okuyup tabloların nasıl bağlandığını, her sütunun nereden geldiğini ve satır kaybettirebilecek kalıpları gösteren araç.',
      problem:
        'Devralınan rapor sorguları yüzlerce satırdır: iç içe CTE’ler, alt sorgular, takma adlar. “Bu sayı nereden geliyor?” ya da “bu sütunu değiştirirsem ne bozulur?” sorusunun cevabı için sorgu baştan sona okunur. Satırları sessizce kaybettiren hatalar da (WHERE yüzünden INNER’a dönen LEFT JOIN, NULL dönen NOT IN) sorgu çalıştığı ve bir sonuç verdiği için çoğu zaman fark edilmez.',
      solution: [
        'Sekiz diyalekt: SQL Server, PostgreSQL, MySQL, Oracle, BigQuery, Snowflake, Databricks, SQLite; diyalekt kendiliğinden tahmin edilir; dbt modelleri de okunur',
        'Power BI: SQL sütunundan ölçüye ve rapor görseline kadar zincir, kullanılmayan ölçü ve sütunlar, kırık başvuru ve görsel uyarıları; tablo başına akış haritası',
        'SSMS paneli ve VS Code eklentisi: bulgular, harita ve sütun kökeni sorgunun yanında durur, yazdıkça yenilenir',
        'Ekip kural ayarı, hazır şema sorgusu ve PR’da değişikliğin etkisi',
        'Harita: kaynak tablolar → CTE ve alt sorgular → sonuç; kenarda join türü, bir kutuya dokununca SQL’deki yeri açılır; telefonda liste görünümü',
        'Sütun kökeni iki yönlü: bir çıktının kaynak sütunlara kadar zinciri ve bir kaynak sütun değişirse etkilenen çıktılar',
        `${PROJE_SAYILARI['sorgu-haritasi'].sqlKural} risk kuralı: koşulsuz join, INNER’a dönen LEFT JOIN, NULL dönen NOT IN, toplamı çoğaltan bire-çok join, her satırı sayan COUNT(CASE … ELSE 0), sıfıra bölme, WHERE’siz UPDATE/DELETE…; her birinde neden ve öneri, güvenli olanlarda düzeltilmiş SQL, dokuzunda sorunu veride gösterecek kontrol sorgusu`,
        'Proje taraması: bir klasördeki SQL dosyaları, Power BI (.pbit, .pbix, .tmdl), dbt, SSIS (.dtsx) ve SSRS (.rdl) birlikte okunur; bir tablo ya da sütun değişirse hangi rapor etkilenir, aynı metrik nerede farklı hesaplanıyor; Excel rapor ve CI kalite kapısı',
        'Hataya dayanıklı: tanımadığı parçayı atlar, “okunamayan parçalar” listesine yazar, kalanı gösterir; prosedür gövdesindeki sorgular tek tek okunur',
        'İsteğe bağlı şema (CREATE TABLE ya da INFORMATION_SCHEMA çıktısı) ile SELECT * ve tablo adı yazılmamış sütunlar da çözülür',
        'Markdown belge ve SVG harita çıktısı; aynı çekirdek yerel bir MCP sunucusu olarak da çalışır',
        'Türkçe ve İngilizce arayüz; sunucu yok, okuma tarayıcıda',
      ],
    },
    en: {
      tagline: 'A tool that reads a long SQL query without running it and shows how the tables connect, where each column comes from and the patterns that may lose rows.',
      problem:
        'Inherited report queries run to hundreds of lines: nested CTEs, subqueries, aliases. To answer “where does this number come from?” or “what breaks if I change this column?” the query is read from top to bottom. Errors that silently lose rows (a LEFT JOIN turned into an INNER JOIN by WHERE, a NOT IN that returns nothing because of NULL) often go unnoticed because the query runs and returns a result.',
      solution: [
        'Eight dialects: SQL Server, PostgreSQL, MySQL, Oracle, BigQuery, Snowflake, Databricks, SQLite; the dialect is guessed automatically; dbt models are read too',
        'Power BI: lineage from a SQL column to a measure and a report visual, unused measures and columns, broken reference and visual warnings; a flow map per table',
        'An SSMS panel and a VS Code extension: findings, map and column lineage sit next to the query and refresh as you type',
        'Team rule settings, a ready schema query and PR change impact',
        'Map: source tables → CTEs and subqueries → result; join types on the edges, tap a box to open its place in the SQL; a list view on phones',
        'Column lineage both ways: an output traced back to its source columns, and the outputs affected if a source column changes',
        `${PROJE_SAYILARI['sorgu-haritasi'].sqlKural} risk rules: unconditional joins, a LEFT JOIN turned INNER, NOT IN returning nothing because of NULL, one-to-many joins that double-count totals, COUNT(CASE … ELSE 0) that counts every row, division by zero, UPDATE/DELETE without WHERE…; each with a reason and a suggestion, a rewritten SQL where it is safe, and in nine of them a check query that shows the problem in the data`,
        'Project scan: SQL files in a folder are read together with Power BI (.pbit, .pbix, .tmdl), dbt, SSIS (.dtsx) and SSRS (.rdl); which report is affected if a table or column changes, where the same metric is calculated differently; Excel report and a CI quality gate',
        'Fault tolerant: parts it does not recognise are skipped and listed as “parts that could not be read”, the rest is shown; queries inside procedure bodies are read one by one',
        'With an optional schema (CREATE TABLE or INFORMATION_SCHEMA output), SELECT * and columns without a table prefix are resolved too',
        'Markdown document and SVG map output; the same core also runs as a local MCP server',
        'English and Turkish interface; no server, the reading runs in the browser',
      ],
    },
    decisions: {
      tr: [
        'Kendi okuyucusu: hazır SQL ayrıştırıcıları tanımadığı tek bir sözdiziminde sorgunun tamamı için hata verir; devralınmış sorguların neredeyse hepsinde böyle bir parça olur',
        'Kurallar veriyi görmez; bu yüzden bulgular “olabilir” diye yazılır, kesin hüküm verilmez',
        'Şema yoksa SELECT * ve sahibi belirsiz sütunlar tahmin edilmez, “belirsiz” diye işaretlenir',
        'Sorgu yalnız sayfanın belleğinde tutulur, adres çubuğuna konmaz; sunucu yok, VPS gerekmedi',
      ],
      en: [
        'Its own reader: ready-made SQL parsers fail on the whole query at a single syntax they do not know, and almost every inherited query has such a part',
        'The rules never see the data, so findings are written as “may” rather than as a final verdict',
        'Without a schema, SELECT * and columns with an unclear owner are not guessed; they are marked “ambiguous”',
        'The query is kept only in the page’s memory and never put in the address bar; no server, so no VPS was needed',
      ],
    },
  },
  {
    slug: 'sentetik-veri-atolyesi',
    kurulum: {
      rehber: GH + 'sentetik-veri-atolyesi/blob/main/KURULUM.md',
      paketler: GH + 'sentetik-veri-atolyesi/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Sentetik Veri Atölyesi',
    nameEn: 'Synthetic Data Workshop',
    category: 'veri',
    hosting: 'static',
    env: 'device',
    url: 'https://sentetik.ysfdurak.com/',
    isaret: 'Sentetik Veri Atölyesi',
    langParam: true,
    repo: GH + 'sentetik-veri-atolyesi',
    tech: ['JavaScript', 'Web Worker', 'OOXML', 'SQL (6 diyalekt)', 'MCP', 'Node.js'],
    og: '/img/sentetik-veri-atolyesi/og.jpg',
    ogEn: '/img/sentetik-veri-atolyesi/og-en.jpg',
    video: {
      src: '/video/sentetik-veri-atolyesi-tanitim-tr.mp4',
      poster: '/video/sentetik-veri-atolyesi-tanitim-tr.webp',
      srcEn: '/video/sentetik-veri-atolyesi-promo-en.mp4',
      posterEn: '/video/sentetik-veri-atolyesi-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Sentetik Veri Atölyesi: Türkiye’ye uygun, tabloları birbiriyle tutarlı sentetik veri setleri (e-ticaret, depo operasyonu, İK) üreten; istenirse bilerek kirletilmiş sürümünü ve cevap anahtarını da veren araç.',
        en: 'Synthetic Data Workshop in 28 seconds: A tool that generates consistent synthetic data sets for Türkiye (e-commerce, warehouse operations, HR), optionally with a deliberately dirty version and an answer key.',
      },
      loop: {
        src: '/video/sentetik-veri-atolyesi-dongu-tr.mp4',
        poster: '/video/sentetik-veri-atolyesi-dongu-tr.webp',
        srcEn: '/video/sentetik-veri-atolyesi-loop-en.mp4',
        posterEn: '/video/sentetik-veri-atolyesi-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Sentetik Veri Atölyesi kısa döngü: önizleme, i̇lişkiler ve cevap anahtarı',
          en: 'Synthetic Data Workshop short loop: preview, relationships and answer key',
        },
      },
    },
    shots: [
      { src: '/img/sentetik-veri-atolyesi/onizleme.webp', srcEn: '/img/sentetik-veri-atolyesi/onizleme-en.webp', w: 1440, h: 900, alt: { tr: 'Önizleme: e-ticaret senaryosunda 8 tablo, 26.536 satır; bütünlük kontrolleri geçti, kirli sürümde 1.349 hata', en: 'Preview: 8 tables and 26,536 rows in the e-commerce scenario; integrity checks passed, 1,349 errors in the dirty version' } },
      { src: '/img/sentetik-veri-atolyesi/iliskiler.webp', srcEn: '/img/sentetik-veri-atolyesi/iliskiler-en.webp', w: 1440, h: 900, alt: { tr: 'İlişkiler: tablolar, birincil ve yabancı anahtarlar ve satır sayıları', en: 'Relationships: tables, primary and foreign keys and row counts' } },
      { src: '/img/sentetik-veri-atolyesi/cevap.webp', srcEn: '/img/sentetik-veri-atolyesi/cevap-en.webp', w: 1440, h: 900, alt: { tr: 'Cevap anahtarı: her hatanın tablosu, satırı, sütunu, hata türü, temiz ve kirli değeri', en: 'Answer key: each error’s table, row, column, error type, clean and dirty value' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, veri tarayıcında üretilir. Sayfa e-ticaret senaryosunun küçük boyutuyla açılır: tabloları, ilişkileri ve doğrulamayı gör, kirli sürüme ve cevap anahtarına bak, “Zip olarak indir” ile CSV, Excel, SQL ve veri sözlüğünü al. Depo operasyonu ya da İK senaryosunu seçip ayarları değiştirebilirsin; aynı tohum hep aynı veriyi verir.',
      en: 'No account, and the data is generated in your browser. The page opens with the small e-commerce scenario: see the tables, relationships and validation, look at the dirty version and the answer key, and get CSV, Excel, SQL and the data dictionary with “Download as zip”. You can switch to the warehouse or HR scenario and change the settings; the same seed always gives the same data.',
    },
    tr: {
      tagline: 'Türkiye’ye uygun, tabloları birbiriyle tutarlı sentetik veri setleri (e-ticaret, depo operasyonu, İK) üreten; istenirse bilerek kirletilmiş sürümünü ve cevap anahtarını da veren araç.',
      problem:
        'Power BI, SQL ya da Python öğrenen biri gerçek şirket verisini kullanamaz; hazır örnek veri setleri ise ya yabancıdır (dolar, ABD eyaletleri, Black Friday), ya tek tablodur, ya da tablolar birbirini tutmaz: kargo siparişten önce teslim edilmiştir, iade edilen sipariş hiç teslim edilmemiştir. Veri temizleme alıştırması için kirli veri bulunsa bile hangi hücrenin neden yanlış olduğunu söyleyen bir cevap yoktur.',
      solution: [
        'Üç senaryo: e-ticaret (8 tablo), depo operasyonu (6 tablo) ve İK (7 tablo); küçük, orta, büyük ya da özel boyut',
        'Tutarlı: her yabancı anahtar karşılığını bulur, tarih sırası mantıklıdır; bütünlük kontrolleri üretimden sonra çalışır ve ekranda gösterilir',
        'Türkiye’ye uygun: illere TÜİK nüfusuyla dağılım, bayramlar ve resmî tatiller, Efsane Cuma ve 11.11, bölgeye göre kargo süresi, İş Kanunu’na göre izin hakkı, ...9,90 fiyatlar ve enflasyon',
        'Ayarlanabilir dönem, mevsimsellik ve senaryo ayarları; “Doğrulama” sekmesi hedef ile gerçekleşeni yan yana koyar',
        'Kirli sürüm: 12 hata türü (yinelenen kayıt, bozuk Türkçe karakter, tarih biçimi, metin olarak sayı, yetim kayıt…) ve her hatanın yerini söyleyen cevap anahtarı',
        'Tek zip: CSV (Türkçe Excel için), Excel, altı diyalektte SQL, JSON, veri sözlüğü ve tarif dosyası; sütun adları Türkçe ya da İngilizce',
        'Aynı tohum her zaman aynı veriyi verir; aynı çekirdek yerel bir MCP sunucusu olarak da çalışır',
        'Türkçe ve İngilizce arayüz; veri tarayıcıda üretilir',
      ],
    },
    en: {
      tagline: 'A tool that generates consistent synthetic data sets for Türkiye (e-commerce, warehouse operations, HR), optionally with a deliberately dirty version and an answer key.',
      problem:
        'Someone learning Power BI, SQL or Python cannot use real company data, and ready-made sample data sets are either foreign (dollars, US states, Black Friday), a single table, or internally inconsistent: a shipment delivered before the order, a return on an order that was never delivered. Even when dirty data can be found for cleaning practice, there is no answer saying which cell is wrong and why.',
      solution: [
        'Three scenarios: e-commerce (8 tables), warehouse operations (6 tables) and HR (7 tables); small, medium, large or custom size',
        'Consistent: every foreign key finds its match and dates follow a sensible order; integrity checks run after generation and are shown on screen',
        'Built for Türkiye: customers spread across provinces by population, religious and public holidays, local shopping days, delivery time by region, leave entitlement under Turkish labour law, ...9.90 prices and inflation',
        'Adjustable period, seasonality and scenario settings; the “Validation” tab puts targets and actuals side by side',
        'Dirty version: 12 error types (duplicates, broken Turkish characters, date formats, numbers stored as text, orphan records…) and an answer key giving the location of every error',
        'One zip: CSV (for Turkish Excel), Excel, SQL in six dialects, JSON, a data dictionary and a recipe file; column names in Turkish or English',
        'The same seed always gives the same data; the same core also runs as a local MCP server',
        'English and Turkish interface; data is generated in the browser',
      ],
    },
    decisions: {
      tr: [
        'Gerçek kişi yok: ad ve soyadlar sık kullanılan adlardan rastgele birleştirilir, e-postalar .test alan adındadır; kimlik, telefon ve kart numarası hiç üretilmez',
        'Cevap anahtarı uygulanınca kirli veri temiz sürüme birebir döner; bu, alıştırmanın doğru kurulduğunun testidir',
        'CSV’de “=”, “+”, “@” ile başlayan hücreler formül olarak çalışmasın diye başına kesme işareti eklenir; Excel dosyasında formül yoktur',
        'Sunucu yok: büyük veri tarayıcıda Web Worker’da üretilir, sayfa donmaz; VPS gerekmedi',
      ],
      en: [
        'No real people: first and last names are combined at random from common names, e-mail addresses use the .test domain; ID, phone and card numbers are never generated',
        'Applying the answer key turns the dirty data back into the clean version exactly; this is the test that the exercise is built correctly',
        'In CSV, cells starting with “=”, “+” or “@” get a leading apostrophe so they never run as formulas; the Excel file has no formulas',
        'No server: large data is generated in a Web Worker in the browser, so the page does not freeze; no VPS was needed',
      ],
    },
  },
  // ── Öğrenme ──────────────────────────────────────────────────────
  {
    slug: 'shiftflow',
    kurulum: {
      rehber: GH + 'ShiftFlow/blob/main/KURULUM.md',
      paketler: GH + 'ShiftFlow/releases',
      yollar: {
        tr: ['Windows: sessiz kurulum, Intune / SCCM / GPO ile dağıtım', 'Veri bilgisayarda kalır', 'Paket SHA256 ile doğrulanır'],
        en: ['Windows: silent install, deploy with Intune / SCCM / GPO', 'Data stays on the PC', 'Package verified with SHA256'],
      },
    },
    name: 'ShiftFlow Data Studio',
    nameEn: 'ShiftFlow Data Studio – Excel Report Workflows',
    category: 'veri',
    hosting: 'desktop',
    env: 'device',
    url: 'https://shiftflow.ysfdurak.com/',
    isaret: 'ShiftFlow',
    download: 'https://github.com/ysfdurak/ShiftFlow/releases/latest',
    demo: {
      tr: 'Kurulum ve hesap gerekmez. “Örnek akışı kur” sentetik vardiya verisi ve personel listesiyle hazır bir akış kurar: adımları tek tek önizleyin, farklı yazılmış değerleri düzeltin, “Yeni günün verisiyle çalıştır” ile aynı adımları ertesi günün verisinde deneyin ve sonucu biçimli Excel olarak indirin. Kendi CSV ya da Excel dosyanızı da yükleyebilirsiniz; hesaplama tarayıcınızda (Python, Pyodide) yapılır, dosya hiçbir sunucuya gitmez. Açık Excel’den okuma, Outlook taslağı, zamanlama ve arşiv yalnız Windows sürümünde.',
      en: 'No install or account needed; the demo opens in English. “Set up the sample flow” sets up a ready flow with synthetic shift data and a staff list: preview each step, fix values spelled differently, re-run the same steps on the next day’s data and download the result as a formatted Excel file. You can also load your own CSV or Excel file; everything runs in your browser (Python via Pyodide) and the file never leaves it. Reading from open Excel workbooks, Outlook drafts, scheduling and the archive are Windows-only. The Windows app switches to English under View → English interface, and formulas accept English Excel function names (IF, ROUND, VLOOKUP). Sample data and column names stay in Turkish, as in the WMS reports the app reads.',
    },
    repo: GH + 'ShiftFlow',
    og: '/img/shiftflow/og.jpg',
    langParam: true, // tarayıcı demosu ?lang=tr|en okur (web/i18n.js)
    tech: ['Python', 'PySide6 (Qt)', 'pandas', 'openpyxl', 'Pyodide (WebAssembly)', 'PyInstaller', 'GitHub Actions (Windows)'],
    shots: [
      { src: '/img/shiftflow/is-akisi.webp', srcEn: '/img/shiftflow/is-akisi-en.webp', w: 1366, h: 768, alt: { tr: 'ShiftFlow iş akışı: solda veri kümeleri ve sırayla uygulanan işlem adımları, sağda seçili adımın sonucu', en: 'ShiftFlow workflow: datasets and ordered steps on the left, the result of the selected step on the right' } },
      { src: '/img/shiftflow/excel-formulleri.webp', srcEn: '/img/shiftflow/excel-formulleri-en.webp', w: 980, h: 420, alt: { tr: 'Excel’den taşıma: raporun yanındaki formüllü sütunlar okunup ShiftFlow formülüne çevrilir ve Excel’in değerleriyle karşılaştırılır', en: 'Moving from Excel: formula columns next to the report are read, converted to ShiftFlow formulas and compared with Excel’s own values' } },
      { src: '/img/shiftflow/gosterge-paneli.webp', srcEn: '/img/shiftflow/gosterge-paneli-en.webp', w: 1100, h: 700, alt: { tr: 'Gösterge paneli: iş akışıyla kaydedilen ve her açılışta güncel sonuçtan hesaplanan kutucuklar', en: 'Dashboard: tiles saved with the workflow and recalculated from the latest result each time' } },
    ],
    video: {
      src: '/video/shiftflow-tanitim-tr.mp4',
      poster: '/video/shiftflow-tanitim-tr.webp',
      srcEn: '/video/shiftflow-promo-en.mp4',
      posterEn: '/video/shiftflow-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '27 saniyede ShiftFlow: rapor adımlarını bir kez kurmak, aynı değerin farklı yazılışlarını yakalayıp düzeltmek ve yeni günün verisiyle aynı akışı tek tıkla yeniden çalıştırmak. Görüntüler tarayıcı demosunun örnek verisinden.',
        en: 'ShiftFlow in 27 seconds, with the English interface: the workflow steps, formula columns moved from Excel and the dashboard. Footage from the app with its sample data.',
      },
      loop: {
        src: '/video/shiftflow-dongu-tr.mp4',
        poster: '/video/shiftflow-dongu-tr.webp',
        srcEn: '/video/shiftflow-loop-en.mp4',
        posterEn: '/video/shiftflow-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'ShiftFlow kısa döngü: yazım uyarısı, düzeltilmiş pivot ve yeni günün verisiyle çalışan adımlar',
          en: 'ShiftFlow short loop in English: workflow steps, formula columns from Excel and the dashboard',
        },
      },
    },
    tr: {
      tagline: 'Excel’de her gün elle yapılan rapor hazırlığını bir kez tanımlayıp her vardiya tek tıkla tekrar çalıştıran Windows uygulaması.',
      problem:
        'Vardiya sonu raporları her gün aynı adımlarla hazırlanır: WMS çıktısını aç, temizle, filtrele, personel listesiyle eşleştir, hesapla, özetle, maille. Adımlar kişinin kafasındadır; biri unutulunca ya da rapor biçimi değişince sonuç sessizce yanlış çıkar.',
      solution: [
        'Temizleme, filtre, DÜŞEYARA benzeri eşleştirme, hesap, pivot ve birleştirme adımları kaydedilir; her adımın sonucu ayrı görülür',
        'Dönem (tarih + vardiya) seçilip “Rapor oluştur” denince aynı akış yeni raporla çalışır; biçim değişikliği ve eksik rapor yakalanır',
        'Excel’de raporun yanına eklenmiş formüllü sütunlar okunur, ShiftFlow formülüne çevrilir ve Excel’in değerleriyle karşılaştırılır',
        'Sonuç grafikli Excel’e yazılır ve dönemiyle arşivlenir; vardiya maili önizlemeyle hazırlanır, onaysız gönderilmez',
        'Veri yalnız bilgisayarda işlenir; kaynak dosyalar değiştirilmez',
      ],
    },
    en: {
      tagline: 'A Windows app that captures the Excel report preparation done by hand every day once, then re-runs it for each shift in one click.',
      problem:
        'End-of-shift reports are prepared with the same steps every day: open the WMS export, clean, filter, match against the staff list, calculate, summarise, email. The steps live in one person’s head; when one is forgotten or the report layout changes, the result is silently wrong.',
      solution: [
        'Cleaning, filter, VLOOKUP-style matching, calculation, pivot and merge steps are recorded; the result of each step can be inspected',
        'Pick the period (date + shift) and “Create report” runs the same flow on the new report; layout changes and missing reports are caught',
        'Formula columns added next to the report in Excel are read, converted to ShiftFlow formulas and checked against Excel’s values',
        'Output goes to a charted Excel file archived with its period; the shift email is prepared with a preview and never sent without approval',
        'Data is processed only on the computer; source files are never changed',
      ],
    },
  },
  {
    slug: 'butce-sapmasi',
    name: 'Bütçe Sapması',
    nameEn: 'Bütçe Sapması – Budget Variance Reporting',
    category: 'veri',
    hosting: 'desktop',
    env: 'device',
    url: 'https://butce.ysfdurak.com/demo/',
    isaret: 'Bütçe Sapması',
    repo: GH + 'butce-sapmasi-rapor-otomasyonu',
    og: '/img/butce-sapmasi/og.jpg',
    langParam: true, // demo ve masaüstü ?lang=tr|en okur (python/web/i18n.js); Excel raporu da İngilizce seçilebilir
    tech: ['Python', 'Pyodide (tarayıcıda Python)', 'openpyxl', 'Excel VBA', 'Power Query'],
    shots: [
      { src: '/img/butce-sapmasi/genel-durum.webp', srcEn: '/img/butce-sapmasi/genel-durum-en.webp', w: 1440, h: 1000, alt: { tr: 'Bütçe Sapması genel durum: en büyük üç bütçe aşımı, bütçe ve gerçekleşen tutarlar, sapma oranı', en: 'Budget variance overview: the three largest overruns, budget and actual totals, variance rate' } },
      { src: '/img/butce-sapmasi/sapma-oncelikleri.webp', srcEn: '/img/butce-sapmasi/sapma-oncelikleri-en.webp', w: 1440, h: 1000, alt: { tr: 'Sapma öncelikleri: brüt bütçe aşımı, aşan bölüm sayısı ve en büyük 10 aşım grafiği', en: 'Variance priorities: gross overrun, number of departments over budget and the 10 largest overruns' } },
      { src: '/img/butce-sapmasi/bolum-analizi.webp', srcEn: '/img/butce-sapmasi/bolum-analizi-en.webp', w: 1440, h: 1000, alt: { tr: 'Bölüm analizi: bölüm ve müdürlük bazında gerçekleşen, bütçe ve sapma', en: 'Department analysis: actual, budget and variance by department and directorate' } },
    ],
    video: {
      src: '/video/butce-tanitim-tr.mp4',
      poster: '/video/butce-tanitim-tr.webp',
      srcEn: '/video/butce-promo-en.mp4',
      posterEn: '/video/butce-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '27 saniyede Bütçe Sapması: bütçe, gerçekleşen ve geçen yıl karşılaştırması, öne çıkan aşımlar, bir kalemin hacim ve birim maliyet etkisiyle kaynağı, dip toplam ve revizyon kontrolleri. Görüntüler sentetik örnek veriden.',
        en: 'Bütçe Sapması in 27 seconds, with the English interface: the overview with the largest overruns, variance priorities and the department analysis. Footage from synthetic sample data.',
      },
      loop: {
        src: '/video/butce-dongu-tr.mp4',
        poster: '/video/butce-dongu-tr.webp',
        srcEn: '/video/butce-loop-en.mp4',
        posterEn: '/video/butce-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Bütçe Sapması kısa döngü: genel durum, kalem ayrıntısı ve sapma öncelikleri',
          en: 'Bütçe Sapması short loop in English: overview, variance priorities and department analysis',
        },
      },
    },
    demo: {
      tr: 'Giriş gerekmez. Sentetik veriyle açılır; Python kodu tarayıcında çalışır, dosyalar hiçbir yere gönderilmez. İlk açılışta Python motoru indirilir (yaklaşık 10 saniye). Arayüz Türkçe ve İngilizce; üretilen Excel raporları Türkçedir.',
      en: 'No sign-in. Opens with synthetic data; the Python code runs in your browser and files are not sent anywhere. The first visit downloads the Python engine (about 10 seconds). The interface is in English and Turkish; the generated Excel reports and the source file names stay in Turkish.',
    },
    tr: {
      tagline: 'Aylık kapanışta bütçe sapmasını kaynak Excel’lerden hesaplayan, en büyük aşımları ve açıklama ihtiyacını öne çıkaran raporlama otomasyonu.',
      problem:
        'Her ay kapanışta bölümlerin maliyet dosyaları, ciro ve endeks Excel’leri elle birleştirilir; bütçe ile gerçekleşen karşılaştırılır, büyük sapmalar için açıklama istenir. İş günler sürer, formül hatası ve önceki ayın yorumunun yanlış satıra taşınması sık olur.',
      solution: [
        'Maliyet klasörü, ciro/kontrol ve endeks Excel’leri ayar dosyasındaki eşleştirmelerle okunur; seçili ay kümesi önceki yılda da aynen uygulanır',
        'Yönetici özeti, önemli sapmalar (eşik + açıklama zorunluluğu), yıl sonu tahmini, hacim ve birim maliyet etkisi',
        'Önceki dönemin açıklamaları inceleme kuyruğuna gelir; toplu onay, onay izi (kim, ne zaman) ve kaynak hücrelere kadar hesap izi',
        'Üç çalıştırma seçeneği: Python yerel panosu, Excel VBA ve makrosuz Power Query şablonu; hepsi aynı hesap kurallarıyla aynı rapor sayfalarını üretir',
        'Veri bilgisayarda kalır; tarayıcı demosu sentetik veriyle çalışır',
      ],
    },
    en: {
      tagline: 'Reporting automation that calculates budget variance from the source Excel files at month-end and brings the largest overruns and the comments they need to the front.',
      problem:
        'At every month-end close, department cost files, revenue and index workbooks are merged by hand; budget is compared with actuals and comments are requested for large variances. It takes days, and formula errors or last month’s comments landing on the wrong line are common.',
      solution: [
        'Cost folder, revenue/control and index workbooks are read through the mappings in a settings file; the selected set of months is applied to the previous year as well',
        'Executive summary, significant variances (threshold + mandatory comment), year-end forecast, volume and unit-cost effects',
        'Previous-period comments come back into a review queue; bulk approval, an approval trail (who, when) and a calculation trail down to the source cells',
        'Three ways to run it: a local Python dashboard, Excel VBA and a macro-free Power Query template; all use the same calculation rules and produce the same report sheets',
        'Data stays on the computer; the browser demo runs on synthetic data',
      ],
    },
  },
  {
    slug: 'measure-sieve',
    kurulum: {
      rehber: GH + 'measure-sieve/blob/main/KURULUM.md',
      paketler: GH + 'measure-sieve/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    name: 'Measure Sieve',
    category: 'veri',
    hosting: 'static',
    env: 'device',
    url: 'https://measure-sieve.ysfdurak.com/',
    isaret: 'Measure Sieve',
    langParam: true,
    repo: GH + 'measure-sieve',
    tech: ['JavaScript', 'JSZip', 'Xpress9', 'TMSL / TMDL', 'MCP', 'Node.js', 'PowerShell'],
    og: '/img/measure-sieve/og.jpg',
    ogEn: '/img/measure-sieve/og-en.jpg',
    video: {
      src: '/video/measure-sieve-tanitim-tr.mp4',
      poster: '/video/measure-sieve-tanitim-tr.webp',
      srcEn: '/video/measure-sieve-promo-en.mp4',
      posterEn: '/video/measure-sieve-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '27 saniyede Measure Sieve: dosyayı bırakınca kullanılmayan measure’lar nedenleriyle listelenir, temizlenmiş kopya oluşturulup doğrulanır; aynı çekirdek Claude’dan da sorulabilir. Görüntüler uygulamanın örnek raporundan.',
        en: 'Measure Sieve in 27 seconds: drop a file and the unused measures are listed with reasons, a cleaned copy is built and verified, and the same core can be asked from Claude. Footage uses the app’s sample report in English.',
      },
      loop: {
        src: '/video/measure-sieve-dongu-tr.mp4',
        poster: '/video/measure-sieve-dongu-tr.webp',
        srcEn: '/video/measure-sieve-loop-en.mp4',
        posterEn: '/video/measure-sieve-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Measure Sieve kısa döngü: sonuç özeti, nedenleriyle measure listesi, temizlik listesi ve doğrulama',
          en: 'Measure Sieve short loop: the result summary, the measure list with reasons, the cleanup list and verification',
        },
      },
    },
    shots: [
      { src: '/img/measure-sieve/sonuc.webp', srcEn: '/img/measure-sieve/sonuc-en.webp', w: 1440, h: 900, alt: { tr: 'Sonuç: 16 measure içinden 5 tanesi kullanılmıyor gibi; aynı formüle sahip measure grubu ve durumlara göre renkli özet', en: 'Result: 5 of 16 measures look unused; a group of measures with the same formula and a colour summary by status' } },
      { src: '/img/measure-sieve/liste.webp', srcEn: '/img/measure-sieve/liste-en.webp', w: 1440, h: 900, alt: { tr: 'Liste: her measure’ın durumu ve nedeni (görselde, formülde, gizli sayfada); sağda güvenli silme sırasıyla temizlik listesi', en: 'List: each measure’s status and reason (in a visual, in a formula, on a hidden page); on the right, the cleanup list in a safe removal order' } },
      { src: '/img/measure-sieve/belgele-soyagaci.webp', srcEn: '/img/measure-sieve/belgele-soyagaci-en.webp', w: 1440, h: 900, alt: { tr: 'Belgele, soyağacı: Ürün Tablosu görselinin sayıları bir Excel dosyası ve bir SQL sunucusundan, iki sorgu ve iki tablo üzerinden geliyor', en: 'Document, lineage: the Product Table visual’s numbers come from an Excel file and a SQL server through two queries and two tables' } },
      { src: '/img/measure-sieve/belgele-iliskiler.webp', srcEn: '/img/measure-sieve/belgele-iliskiler-en.webp', w: 1440, h: 900, alt: { tr: 'Belgele, tablolar ve ilişkiler: ilişki diyagramı, çift yönlü filtre ve ilişkisiz tablo uyarısı, tablo listesi; altta devir belgesi', en: 'Document, tables and relationships: the relationship diagram, a bidirectional filter and an unrelated table warning, the table list; the handover document below' } },
      { src: '/img/measure-sieve/belgele-saglik.webp', srcEn: '/img/measure-sieve/belgele-saglik-en.webp', w: 1440, h: 900, alt: { tr: 'Belgele, sağlık: örnek raporda 127 kuraldan 7’sinde bulgu var; bulgular önem başlıklarına ayrılmış, iki yönlü süzen ilişkinin neden sorun olduğu ve ne yapılacağı açık', en: 'Document, health: 7 of 127 rules have findings in the sample report; findings are grouped by importance, with the reason and the fix open for a relationship that filters both ways' } },
      { src: '/img/measure-sieve/dogrulama.webp', srcEn: '/img/measure-sieve/dogrulama-en.webp', w: 1440, h: 900, alt: { tr: 'Temizlenmiş kopya: seçilenler çıkarılmış yeni dosya yeniden taranıp aslıyla karşılaştırılır; doğrulama geçti', en: 'Cleaned copy: the new file without the selected items is scanned again and compared with the original; verification passed' } },
    ],
    demo: {
      tr: 'Hesap gerekmez, dosyan bilgisayarından çıkmaz. Sayfa örnek bir satış raporuyla açılır: kullanılmayan measure’ları ve nedenlerini gör, “Kopyayı oluştur ve doğrula” ile temizlenmiş kopyayı üret. Üstten Belgele’ye geçince aynı rapor için veri soyağacını, ilişkileri ve measure açıklamalarını görür, devir belgesini indirirsin. Kendi PBIX, PBIT ya da PBIP dosyanı da bırakabilirsin; veri satırları hiç okunmaz, yalnızca model tanımı.',
      en: 'No account, and your file never leaves your computer. The page opens with a sample sales report: see the unused measures and the reasons, then use “Build and verify the copy” to produce a cleaned copy. Switch to Document at the top to see the same report’s data lineage, relationships and measure explanations, and download the handover document. You can also drop your own PBIX, PBIT or PBIP file; no data rows are read, only the model definition.',
    },
    tr: {
      tagline: 'Power BI modelinde hangi measure, sütun ve tabloların gerçekten kullanıldığını bulan, kullanılmayanları temizleyip kopyayı doğrulayan; modelin ne yaptığını da soyağacı, ilişkiler ve devir belgesiyle anlatan araç.',
      problem:
        'Power BI raporları büyüdükçe modelde kimsenin kullanmadığı measure’lar birikir: eski denemeler, aynı hesabı yapan iki ayrı measure, artık hiçbir görselde olmayan alanlar. Bunlar raporu açanın kafasını karıştırır, hangisinin doğru olduğu sorulur. Elle temizlemek riskli: bir measure başka bir formülün, gizli bir sayfanın ya da güvenlik rolünün içinde kullanılıyor olabilir ve silinince rapor bozulur. Raporu devralan kişi de aynı soruyla başlar: bu sayı hangi dosyadan geliyor, hangi measure ne hesaplıyor?',
      solution: [
        'PBIX, PBIT, PBIP (TMSL ve TMDL; eski ve PBIR rapor biçimi) ve model.bim okunur; PBIX’in sıkıştırılmış modeli tarayıcıda açılır',
        'Her öğe için durum ve neden: kullanılıyor, dolaylı kullanım, kontrol et (gizli sayfa, yer imi), zincirleme ve kullanılmıyor gibi',
        'Aynı formüle sahip measure’lar ve raporda kullanılıp modelde artık bulunmayan alanlar bildirilir',
        'Güvenli silme sırası; Tabular Editor betiği ve Power Query adımı üretilir',
        'Temizlenmiş kopya (PBIT ve PBIP): seçilenler çıkarılmış yeni dosya; aslına dokunulmaz',
        'Yapısal doğrulama: kopya yeniden taranır, rapor alanları ve formül başvuruları aslıyla karşılaştırılır',
        'Sayısal doğrulama (MCP, Windows): açık Power BI Desktop’ta görsellerin değerleri temizlikten önce ve sonra hesaplanıp karşılaştırılır',
        'Belgele: veri soyağacı (kaynak → Power Query → tablo → measure → görsel, iki yönde; M kodu çalıştırılmadan okunur), ilişki diyagramı ve riskli ilişki uyarıları',
        'Belgele, Sağlık: 127 kural, altı başlıkta. Formülü çalışan ama yanlış sayı veren measure’ları (kopyalanıp değiştirilmemiş dal, hiç sağlanmayan koşul, yanlış döneme bölünen artış oranı), veri kaynağını ve rapor sayfalarını denetler; her birinde neden ve ne yapılacağı yazar. PBIX’te kullanılmayan sütunların kaç MB tuttuğu da görünür',
        'Ekip ayarları: bilerek bırakılan bulgu nedeniyle ve istenirse son günüyle kaydedilir; kuruma özel kural kod yazmadan eklenir, Tabular Editor için yazılmış kural dosyası da okunur',
        'Bir measure’ı adım adım sınama: değişkenleri, payı, paydayı ve her süzgecin etkisini ayrı sütunda gösteren DAX sorgusu hazırlar; Power BI Desktop’ın DAX sorgu görünümüne yapıştırılır',
        'Power BI Desktop düğmesiyle (Windows) açık modelde düzenleme: ad değiştirme, aynı measure’ları birleştirme, toplu klasör, biçim ve açıklama. Her değişiklik önce yazılır, onaydan sonra yapılır, geri alınabilir',
        'Belgele: measure açıklamaları (modeldeki açıklama ya da formülden kural tabanlı Türkçe cümle) ve devir belgesi (Markdown ya da yazdırılabilir sayfa, elle doldurulacak kontrol listesiyle)',
        'Aynı çekirdek bir MCP sunucusu olarak da çalışır; Claude’a “bu raporda kullanılmayan measure’lar hangileri?” ya da “bu kartın sayısı nereden geliyor?” diye sorulabilir',
        'Türkçe ve İngilizce arayüz; sunucu yok, analiz tarayıcıda',
      ],
    },
    en: {
      tagline: 'A tool that finds which measures, columns and tables in a Power BI model are really used, cleans up the unused ones and verifies the copy; it also explains what the model does with lineage, relationships and a handover document.',
      problem:
        'As Power BI reports grow, measures nobody uses pile up in the model: old experiments, two measures doing the same sum, fields no visual shows any more. They confuse whoever opens the report, and people start asking which one is right. Cleaning by hand is risky: a measure may be used inside another formula, on a hidden page or in a security role, and the report breaks when it is deleted. Whoever takes over the report starts with the same question: which file does this number come from, and what does each measure calculate?',
      solution: [
        'Reads PBIX, PBIT, PBIP (TMSL and TMDL; legacy and PBIR reports) and model.bim; the compressed PBIX model is opened in the browser',
        'A status and a reason for every item: used, indirect use, check (hidden page, bookmark), chained and looks unused',
        'Flags measures with the same formula and fields the report uses that no longer exist in the model',
        'A safe removal order; a Tabular Editor script and a Power Query step are generated',
        'Cleaned copy (PBIT and PBIP): a new file without the selected items; the original is untouched',
        'Structural verification: the copy is scanned again and its report fields and formula references are compared with the original',
        'Numeric verification (MCP, Windows): visual values are computed in an open Power BI Desktop before and after cleanup and compared',
        'Document: data lineage (source → Power Query → table → measure → visual, in both directions; the M code is read, never run), a relationship diagram and risky-relationship warnings',
        'Document, Health: 127 rules in six groups. They check measures whose formula runs but returns the wrong number (a copied branch that was not changed, a condition that is never met, growth divided by the wrong period), the data sources and the report pages; each comes with the reason and what to do. For PBIX you also see how many MB the unused columns take',
        'Team settings: a finding left on purpose is saved with its reason and an optional last day; your own rules are added without code, and a rule file written for Tabular Editor is read as well',
        'Testing a measure step by step: it prepares a DAX query that shows the variables, numerator, denominator and the effect of each filter in separate columns; paste it into the DAX query view in Power BI Desktop',
        'Editing the open model with the Power BI Desktop button (Windows): rename, merge identical measures, set folder, format and description in bulk. Each change is listed first, made after you confirm, and can be undone',
        'Document: measure explanations (the model’s own description, or a rule-based sentence from the formula) and a handover document (Markdown or a printable page, with a checklist to fill in)',
        'The same core runs as an MCP server; you can ask Claude “which measures are unused in this report?” or “where does this card’s number come from?”',
        'English and Turkish interface; no server, the analysis runs in the browser',
      ],
    },
    decisions: {
      tr: [
        '“Kullanılmıyor gibi” kesin hüküm değildir: yüklenmeyen raporlar, Excel pivotları ve dışarıdan yazılan sorgular görülemez; araç bunu açıkça söyler',
        'PBIX’e yazılmaz: model veriyle birlikte özel bir sıkıştırmayla saklanıyor ve Microsoft içini değiştirmeyi desteklemiyor; dosya bozulursa veri de gider. Bunun yerine PBIP’e kaydetme ya da Tabular Editor betiği önerilir',
        'Veri satırları hiç okunmaz, yalnızca model tanımı: hem gizlilik hem hız için',
        'Raporda, rolde, ilişkide kullanılan ya da kalan bir öğeyi bozan hiçbir şey otomatik silinmez',
      ],
      en: [
        '“Looks unused” is not a final verdict: reports you did not load, Excel pivots and queries written from outside cannot be seen, and the tool says so openly',
        'PBIX files are never written: the model is stored with the data in a special compression Microsoft does not support editing, and a broken file loses the data too. Saving as PBIP or running the Tabular Editor script is suggested instead',
        'No data rows are read, only the model definition: for privacy and for speed',
        'Nothing used in the report, a role or a relationship, or anything whose removal would break a remaining item, is removed automatically',
      ],
    },
    caseStudy: {
      tr: { role: 'Fikir, modelde biriken ve kafa karıştıran kullanılmayan measure’ları bulup temizleme ihtiyacımdan çıktı. PBIX dosyalarıyla çalışması, bulunanların otomatik çıkarılabilmesi ve öncesi-sonrası doğrulamanın (sayısal doğrulama dahil) olması benim şartlarımdı; kod yapay zekâ (Claude) ile yazıldı. İlk sürüm “Ölçü Eleği” adıyla bir claude.ai sayfası olarak başladı; Türkçe karakter içermeyen ve “measure” terimini kullanan bir ad istediğim için Measure Sieve oldu. Windows testleri tamamlandı.' },
      en: { role: 'The idea came from needing to find and clean up the unused measures that pile up in a model and confuse people. Working with PBIX files, being able to remove what it finds automatically, and a before-and-after verification (including numeric checks) were my requirements; the code was written with AI (Claude). The first version started as a claude.ai page called “Ölçü Eleği”; I wanted a name without Turkish characters that uses the term “measure”, so it became Measure Sieve. The Windows tests are done.' },
    },
  },
  {
    slug: 'kesit',
    guides: [
      { title: 'DAX CALCULATE nasıl kullanılır?', url: '/tr/rehber/dax-calculate-nasil-kullanilir/' },
      { title: 'Pivot tablo (özet tablo) nasıl yapılır?', url: '/tr/rehber/pivot-tablo-nasil-yapilir/' },
      { title: 'DÜŞEYARA nasıl yapılır?', url: '/tr/rehber/duseyara-nasil-yapilir/' },
    ],
    kurulum: {
      rehber: GH + 'kesit-sql/blob/main/KURULUM.md',
      paketler: GH + 'kesit-sql/releases',
      yollar: {
        tr: ['Kurum ağındaki web sunucusuna kopyalanır (IIS, nginx); sunucu programı gerekmez', 'Kurum kopyasında kullanım ölçümü yok; dış adresler listelenir', 'Paket SHA256 ile doğrulanır'],
        en: ['Copy to any internal web server (IIS, nginx); no server program needed', 'No usage analytics in the organisation copy; external addresses are listed', 'Package verified with SHA256'],
      },
    },
    caseStudy: {
      tr: { role: "SQL, Power BI ve Python uygulamalarını önce kendi çalışmam için yaptım, sonra kapsamı genişletip Kesit paketi olarak yayımladım; istatistik ve Excel uygulamaları sonradan eklendi. Hangi konuların, ortak veri setlerinin ve rol yollarının olacağına ben karar verdim; ders içeriği ve kod yapay zekâ (Claude) ile yazıldı." },
      en: { role: "I first built the SQL, Power BI and Python apps for my own study, then widened the scope and published them as the Kesit suite; the statistics and Excel apps came later. I decided the topics, the shared datasets and the role paths; the lesson content and the code were written with AI (Claude)." },
    },
    name: 'Kesit (SQL, Power BI, Python, İstatistik, Excel)',
    nameEn: 'Kesit (SQL, Power BI, Python, Statistics, Excel)',
    category: 'ogrenme',
    turkishOnly: {
      en: 'Built for Turkish speakers: Kesit’s whole point is teaching data skills in Turkish, so the apps, lessons and exercises stay in Turkish. “Try it” opens an English guide that explains each app and screen; it stays on across all five apps.',
    },
    hosting: 'external',
    env: 'device',
    url: 'https://kesit.ysfdurak.com/',
    isaret: 'Kesit',
    langParam: true,
    apps: [
      { label: 'SQL', url: 'https://kesit.ysfdurak.com/sql/' },
      { label: 'Power BI', url: 'https://kesit.ysfdurak.com/powerbi/' },
      { label: 'Python', url: 'https://kesit.ysfdurak.com/python/' },
      { label: 'İstatistik', labelEn: 'Statistics', url: 'https://kesit.ysfdurak.com/istatistik/' },
      { label: 'Excel', url: 'https://kesit.ysfdurak.com/excel/' },
    ],
    repos: [
      { label: 'SQL', url: GH + 'kesit-sql' },
      { label: 'Power BI', url: GH + 'kesit-powerbi' },
      { label: 'Python', url: GH + 'kesit-python' },
      { label: 'İstatistik', labelEn: 'Statistics', url: GH + 'kesit-istatistik' },
      { label: 'Excel', url: GH + 'kesit-excel' },
    ],
    tech: ['JavaScript', 'SQLite (sql.js)', 'Pyodide', 'DAX benzetim motoru', 'PWA'],
    og: '/img/kesit/og.jpg',
    video: {
      src: '/video/kesit-tanitim-tr.mp4',
      poster: '/video/kesit-tanitim-tr.webp',
      srcEn: '/video/kesit-promo-en.mp4',
      posterEn: '/video/kesit-promo-en.webp',
      w: 1920,
      h: 1080,
      caption: {
        tr: '30 saniyede Kesit: SQL’de tarayıcıdaki veritabanına sorgu, Power BI’da DAX ölçüsü ve yıl dilimleyicisi, Python dersi ve istatistikte tek bir uzun işlemin ortalamayı nasıl değiştirdiği.',
        en: 'Kesit in 30 seconds: a SQL query on the in-browser database, a DAX measure with a year slicer in Power BI, a Python lesson and how one long task moves the mean in statistics. The interface is Turkish.',
      },
      loop: {
        src: '/video/kesit-dongu-tr.mp4',
        poster: '/video/kesit-dongu-tr.webp',
        srcEn: '/video/kesit-loop-en.mp4',
        posterEn: '/video/kesit-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Kesit kısa döngü: SQL sorgusu, DAX grafiği, Python dersi ve istatistik görseli',
          en: 'Kesit short loop: SQL query, DAX chart, Python lesson and a statistics visual',
        },
      },
    },
    shots: [
      { src: '/img/kesit/sql-alistirma.webp', srcEn: '/img/kesit/sql-alistirma-en.webp', w: 1280, h: 800, alt: { tr: 'Kesit SQL: tarayıcıdaki veritabanında yazılan sorgu anında denetlenir; görev, örnek tablo ve sonuç yan yana', en: 'Kesit SQL with the English guide: a GROUP BY exercise checked instantly against the in-browser database; English labels sit under the Turkish menu' } },
      { src: '/img/kesit/powerbi-rapor.webp', srcEn: '/img/kesit/powerbi-rapor-en.webp', w: 1280, h: 760, alt: { tr: 'Kesit Power BI: adım adım anlatılan örnek finansal performans raporu, yer işaretleri ve alan parametreleriyle', en: 'Kesit Power BI with the English guide: the sample reports page — 24 reports and 104 pages, each explained step by step' } },
      { src: '/img/kesit/python-kod.webp', srcEn: '/img/kesit/python-kod-en.webp', w: 1280, h: 800, alt: { tr: 'Kesit Python: tarayıcıda çalışan gerçek Python ile kod editörü ve çıktı', en: 'Kesit Python with the English guide: real Python running in the browser, code and output side by side' } },
      { src: '/img/kesit/istatistik-vaka.webp', srcEn: '/img/kesit/istatistik-vaka-en.webp', w: 1366, h: 860, alt: { tr: 'Kesit İstatistik: ortak kurgusal veriyle vaka; sonucu okuma ve iş kararına çevirme adımları', en: 'Kesit Statistics with the English guide: a case on the shared data — reading the result and turning it into a business decision' } },
    ],
    demo: {
      tr: 'Hesap ve kurulum yok: Kesit sayfasından bir uygulama seç, seviye testini çöz ya da rolüne uygun öğrenme yolundan başla. İlerleme yalnızca tarayıcında saklanır, Profil’den dosyaya yedeklenip başka cihazda yüklenebilir; site bir kez açıldıktan sonra internetsiz de çalışır.',
      en: 'No account or setup: pick an app on the Kesit page, take the placement test or start the learning path for your role. Progress stays in your browser and can be backed up to a file and loaded on another device; after the first visit the apps also work offline. The interface is in Turkish.',
    },
    tr: {
      tagline: 'Veri işinin temel becerilerini (Excel, SQL, Power BI, Python, istatistik) Türkçe ve yaparak öğreten, tarayıcıda çalışan eğitim paketi.',
      problem:
        'Veri alanına geçmek isteyenler araçları dağınık, çoğu İngilizce kaynaklardan öğreniyor; kurulum ve hesap engeline takılıyor, yazdıkları kodun doğru olup olmadığını göremiyor. Bu araçları aynı iş senaryosu üzerinde birbirine bağlayan bir çalışma alanı da yok.',
      solution: [
        `Kesit SQL: ${sayiTr('kesit-sql', 'ders')} ders ve ${sayiTr('kesit-sql', 'alistirma')} alıştırma; tarayıcıda çalışan veritabanı, kendi veritabanına kurulan 7 veri seti paketi, altı SQL türünün yazımı (SQL Server, PostgreSQL, MySQL, Oracle, BigQuery, SQLite), SQL Arena ve dedektif vakaları`,
        `Kesit Power BI: ${sayiTr('kesit-powerbi', 'ders')} ders ve ${sayiTr('kesit-powerbi', 'alistirma')} alıştırma (görsel ve model kurma dahil); DAX’ı benzeten 260 fonksiyonlu motor, adım adım anlatılan ${sayiTr('kesit-powerbi', 'rapor')} örnek rapor, Desktop çalışma paketi, PL-300 ve DP-600 hazırlığı`,
        `Kesit Python: ${sayiTr('kesit-python', 'ders')} ders ve ${sayiTr('kesit-python', 'alistirma')} alıştırma; tarayıcıda gerçek Python (Pyodide), otomasyondan makine öğrenmesine ve LLM uygulamalarına, 250 Arena problemi`,
        `Kesit İstatistik: ${sayiTr('kesit-istatistik', 'modul')} modülde ${sayiTr('kesit-istatistik', 'ders')} ders; her derste Kesit verisiyle en az 3 uygulamalı görev (toplam ${sayiTr('kesit-istatistik', 'gorev')}), ders başına Python defteri ve modül başına Excel kitabı; sonucu iş kararına çevirme, her açılışta yeni sayı üreten alıştırma atölyesi`,
        `Kesit Excel: ${sayiTr('kesit-excel', 'ders')} ders ve ${sayiTr('kesit-excel', 'alistirma')} alıştırma; tarayıcıdaki Excel ızgarasında Türkçe formül adları, özet tablo, Power Query, veritabanı işlevleri, grafik, makro ve Çözücü; her dersin alıştırmaları Excel kitabı olarak da iner; işlev adları gerçek Türkçe Excel’de doğrulandı`,
        'SQL, Power BI, Python ve İstatistik’te ortak kurgusal veri setleri (Anadolu Market, Ilgaz Bank, Kanat Havayolları, Lezzet Kurye, Pusula İK, Pedal İzmir); aynı soru farklı araçlarla çözülür',
        'Role göre öğrenme yolları, seviye testi, aralıklı tekrar, sınavlar ve mülakat soruları',
        'Sunucu ve hesap yok: ilerleme tarayıcıda, dosyaya yedeklenir; çevrimdışı çalışır. Alıştırma çözümleri otomatik denetimlerle doğrulanır',
      ],
    },
    en: {
      tagline: 'A browser-based training suite that teaches the core data skills (Excel, SQL, Power BI, Python, statistics) hands-on, in Turkish.',
      problem:
        'People moving into data roles learn the tools from scattered, mostly English sources, get stuck on setup and sign-ups, and cannot tell whether their code is right. There is also no workspace that ties these tools together on the same business scenario.',
      solution: [
        `Kesit SQL: ${sayiEn('kesit-sql', 'ders')} lessons and ${sayiEn('kesit-sql', 'alistirma')} exercises; an in-browser database, 7 dataset packs to install in your own database, six SQL dialects (SQL Server, PostgreSQL, MySQL, Oracle, BigQuery, SQLite), SQL Arena and detective cases`,
        `Kesit Power BI: ${sayiEn('kesit-powerbi', 'ders')} lessons and ${sayiEn('kesit-powerbi', 'alistirma')} exercises (including building visuals and models); a DAX-emulating engine with 260 functions, ${sayiEn('kesit-powerbi', 'rapor')} sample reports explained step by step, a Desktop practice pack, PL-300 and DP-600 prep`,
        `Kesit Python: ${sayiEn('kesit-python', 'ders')} lessons and ${sayiEn('kesit-python', 'alistirma')} exercises; real Python in the browser (Pyodide), from automation to machine learning and LLM apps, 250 Arena problems`,
        `Kesit Statistics: ${sayiEn('kesit-istatistik', 'ders')} lessons in ${sayiEn('kesit-istatistik', 'modul')} modules; at least 3 hands-on tasks on Kesit data in every lesson (${sayiEn('kesit-istatistik', 'gorev')} in total), a Python notebook per lesson and an Excel workbook per module; turning results into business decisions, a practice workshop that generates new numbers each time`,
        `Kesit Excel: ${sayiEn('kesit-excel', 'ders')} lessons and ${sayiEn('kesit-excel', 'alistirma')} exercises; Turkish formula names, pivots, Power Query, database functions, charts, macros and Solver on an in-browser Excel grid; each lesson’s exercises also download as an Excel workbook; function names verified in real Turkish Excel`,
        'Shared fictional datasets across the SQL, Power BI, Python and Statistics apps (Anadolu Market, Ilgaz Bank, Kanat Airlines, Lezzet Kurye, Pusula HR, Pedal İzmir); the same question is solved with different tools',
        'Role-based learning paths, placement tests, spaced review, exams and interview questions',
        'No server or account: progress stays in the browser, backs up to a file and works offline. Exercise solutions are verified by automated checks',
      ],
    },
  },
  {
    slug: 'ingilizce-atolyesi',
    caseStudy: {
      tr: { role: "Türkçe konuşanlar için bir İngilizce öğrenme uygulaması olarak birkaç oturumda Claude ile geliştirdim. Sıcak, oyunsu görsel dil, YDS ve YÖKDİL hazırlığına öncelik verilmesi ve uygulamanın ticari olmadan tarayıcıda ve telefonda kalması benim kararlarım; içerik ve kod yapay zekâ (Claude) ile yazıldı." },
      en: { role: "I developed it with Claude over several sessions as an English learning app for Turkish speakers. The warm, playful look, putting YDS and YÖKDİL exam prep first and keeping it non-commercial in the browser and on the phone are my decisions; the content and the code were written with AI (Claude)." },
    },
    name: 'İngilizce Atölyesi',
    category: 'ogrenme',
    turkishOnly: {
      en: 'Built for Turkish speakers learning English: explanations, feedback and the exam prep (YDS, e-YDS, YÖKDİL) are in Turkish, so the app stays in Turkish. “Try it” opens an English guide that explains each section, with small English labels under the menus.',
    },
    hosting: 'static',
    env: 'device',
    url: 'https://ingilizce-atolyesi.ysfdurak.com/',
    isaret: 'İngilizce Öğrenme Atölyesi',
    langParam: true,
    repo: GH + 'ingilizce-ogrenme-atolyesi',
    tech: ['HTML', 'CSS', 'JavaScript', 'PWA'],
    og: '/img/ingilizce-atolyesi/og.jpg',
    video: {
      src: '/video/ingilizce-atolyesi-tanitim-tr.mp4',
      poster: '/video/ingilizce-atolyesi-tanitim-tr.webp',
      srcEn: '/video/ingilizce-atolyesi-promo-en.mp4',
      posterEn: '/video/ingilizce-atolyesi-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede İngilizce Atölyesi: Türkçe konuşanlar için A1–C2 İngilizce öğrenme ve YDS, e-YDS, YÖKDİL hazırlık uygulaması.',
        en: 'İngilizce Atölyesi in 28 seconds: An A1–C2 English learning and YDS, e-YDS, YÖKDİL exam prep app for Turkish speakers.',
      },
      loop: {
        src: '/video/ingilizce-atolyesi-dongu-tr.mp4',
        poster: '/video/ingilizce-atolyesi-dongu-tr.webp',
        srcEn: '/video/ingilizce-atolyesi-loop-en.mp4',
        posterEn: '/video/ingilizce-atolyesi-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'İngilizce Atölyesi kısa döngü: bugün, tekrar ve yazma kontrolü',
          en: 'İngilizce Atölyesi short loop: today, review and writing check',
        },
      },
    },
    shots: [
      { src: '/img/ingilizce-atolyesi/bugunku-plan.webp', srcEn: '/img/ingilizce-atolyesi/bugunku-plan-en.webp', w: 1440, h: 900, alt: { tr: 'Bugün: Tekrar, yeni kelimeler, ünite adımı ve hikâyeyle uygulama; üç günlük aradan sonra 30 tekrarın en kritik 10 tanesi bugüne bırakılmış', en: 'Today with the English guide: review, new words, a unit step and a story to apply them; after a three-day break the 10 most urgent of 30 reviews are kept for today' } },
      { src: '/img/ingilizce-atolyesi/aralikli-tekrar.webp', srcEn: '/img/ingilizce-atolyesi/aralikli-tekrar-en.webp', w: 1440, h: 900, alt: { tr: 'Tekrar: kelimeler, dilbilgisi, deyimler ve yanlışlar tek kuyrukta; her biri unutmaya yaklaştığı sırada sorulur, takvime günlük hatırlatıcı eklenir', en: 'Review: words, grammar, idioms and mistakes in one queue, each asked as it is about to be forgotten; a daily reminder can be added to the calendar' } },
      { src: '/img/ingilizce-atolyesi/yazma-kontrolu.webp', srcEn: '/img/ingilizce-atolyesi/yazma-kontrolu-en.webp', w: 1440, h: 900, alt: { tr: 'Yazma kontrolü: sık yapılan hatalar bağlantı olmadan yakalanır ve Türkçe açıklanır; "can riding" ya da "discussed about" gibi kalıplar işaretlenir', en: 'Writing check: common mistakes are caught offline and explained in Turkish; phrases such as "can riding" or "discussed about" are flagged' } },
      { src: '/img/ingilizce-atolyesi/adim-adim-cozum.webp', srcEn: '/img/ingilizce-atolyesi/adim-adim-cozum-en.webp', w: 1440, h: 900, alt: { tr: 'Sınavda adım adım çözüm: ipuçları, her yanlış şıkkın neden yanlış olduğu ve özne, yüklem, yan cümleleriyle cümleyi parçalama', en: 'Step-by-step exam solution: clues, why each wrong option is wrong, and a sentence breakdown into subject, verb and clauses' } },
      { src: '/img/ingilizce-atolyesi/rol-oyunu.webp', srcEn: '/img/ingilizce-atolyesi/rol-oyunu-en.webp', w: 1440, h: 900, alt: { tr: 'Rol oyunu: yöneticiye durum güncellemesi; cevap konuşarak ya da yazarak verilir, beklenen kalıp yoksa ipucu ve örnek cevap gelir', en: 'Role-play: a status update to a manager; answer by voice or by typing, with a hint and a model answer when the expected phrase is missing' } },
      { src: '/img/ingilizce-atolyesi/dilbilgisi-dersi.webp', srcEn: '/img/ingilizce-atolyesi/dilbilgisi-dersi-en.webp', w: 1440, h: 900, alt: { tr: 'Dilbilgisi dersi: Türkçe konu anlatımı, tablo ve sesli örnek cümleler', en: 'Grammar lesson with the English guide: the explanation in Turkish, a table and example sentences with audio' } },
      { src: '/img/ingilizce-atolyesi/kesfet.webp', srcEn: '/img/ingilizce-atolyesi/kesfet-en.webp', w: 1440, h: 900, alt: { tr: 'Keşfet ekranı: kelimeler, kalıplar, kelime aileleri, deyimler, dilbilgisi, sık hatalar, yazma ve sınav merkezi', en: 'Explore screen with English labels under each section: words, collocations, word families, idioms, grammar, common mistakes, writing and the exam centre' } },
    ],
    demo: {
      tr: 'Hesap gerekmez: aç, bir dakikalık tanışmada hedefini (genel, sınav, iş, seyahat, okul), günlük süreni ve seviyeni seç; günlük plan hemen hazırlanır. İlerleme yalnızca tarayıcında saklanır, Profil’den dosyaya yedeklenebilir.',
      en: 'No account needed: open it, pick your goal (general, exam, work, travel, school), daily time and level in a one-minute intro, and the daily plan is ready. Progress stays in your browser and can be backed up to a file from Profile. The interface is in Turkish.',
    },
    tr: {
      tagline: 'Türkçe konuşanlar için A1–C2 İngilizce öğrenme ve YDS, e-YDS, YÖKDİL hazırlık uygulaması.',
      problem:
        'İngilizce öğrenenler seviyelerine uygun içeriği dağınık kaynaklarda arıyor, kelimeleri bağlamsız ezberleyip unutuyor ve ilerlemelerini göremiyor. Hataların neden yapıldığı da çoğu zaman Türkçe açıklanmıyor.',
      solution: [
        'Her gün tek akış: Tekrar → Yeni → Cümle kur → Ünite → Uygula; hedefe (YDS, YÖKDİL alanı, iş, seyahat) ve seviyeye göre, tahmini süresiyle',
        'A1–C2 müfredatı: 75 tema ünitesi ve 193 dilbilgisi konusu, Türkçe konu anlatımı ve alıştırmalar',
        '15.000’den fazla kelime ve kalıp; 165 hikâye, 175 diyalog ve dinleme etkinlikleri ile bağlam içinde çalışma',
        'Tek tekrar motoru (FSRS-6): kelime, konu, deyim ve yanlışlar unutmaya yaklaştıkları anda sorulur; aralık cevaplara göre kişiye özel, uzun aradan sonra birikmiş tekrar günlere yayılır',
        'Türklerin en sık yaptığı hatalar, deyimler ve kelime aileleri için ayrı bölümler; yazdığın metinde sık hataları bağlantısız yakalayan yazma kontrolü',
        'İş İngilizcesi (e-posta, toplantı, sunum, müzakere), Mülakat İngilizcesi (STAR kontrolü) ve konuşarak ya da yazarak oynanan rol oyunları',
        'YDS, e-YDS ve YÖKDİL için özgün denemeler; her soruda adım adım çözüm ve cümle parçalama, 17 sınav taktiği, soru türü raporu, alan çalışması (sağlık, sosyal, fen) ve 4.702 kayıtlı sınav sözlüğü',
        'Hesap ve sunucu yok: ilerleme tarayıcıda saklanır, dosyaya yedeklenir; telefona uygulama gibi kurulabilir (PWA)',
      ],
    },
    en: {
      tagline: 'An A1–C2 English learning and YDS, e-YDS, YÖKDİL exam prep app for Turkish speakers.',
      problem:
        'English learners hunt for level-appropriate material across scattered sources, memorise words without context and forget them, and cannot see their progress. Why a mistake was made is rarely explained in Turkish.',
      solution: [
        'One flow every day: Review → New → Make a sentence → Unit → Apply, tuned to your goal (YDS, a YÖKDİL field, work, travel) and level, with an estimated time',
        'A1–C2 curriculum: 75 themed units and 193 grammar topics, explained in Turkish with exercises',
        'Over 15,000 words and collocations; learning in context with 165 stories, 175 dialogues and listening activities',
        'One review engine (FSRS-6): words, grammar topics, idioms and mistakes come back just before you would forget them; intervals adapt to your answers, and after a long break the backlog is spread over the next days',
        'Separate sections for the mistakes Turkish speakers make most, idioms and word families; a writing check that catches common mistakes offline',
        'Business English (emails, meetings, presentations, negotiating), Interview English (with a STAR-method check) and role-plays answered by voice or by typing',
        'Original practice tests for YDS, e-YDS and YÖKDİL with a step-by-step solution and sentence breakdown for every question, 17 exam tactics, a question-type report, field study (health, social sciences, science) and a 4,702-entry exam glossary',
        'No account or server: progress stays in the browser and backs up to a file; installable on a phone (PWA)',
      ],
    },
  },
  {
    slug: 'kivilcim',
    caseStudy: {
      tr: { role: 'Kendi oyun molalarım için başladım, sonra 7 alanda 50 oyuna büyüttüm. Hangi alanların olacağı, 10 düzeyli zorluk ve yıldız eşikleri, hesap gerektirmeyen tasarım ve projeyi bu kapsamla kapatma kararı benden; kod yapay zekâ (Claude) ile yazıldı.' },
      en: { role: 'I started it for my own short breaks and grew it to 50 games in 7 areas. The areas, the 10-level difficulty and star thresholds, the no-account design and the decision to close the project at this scope are mine; the code was written with AI (Claude).' },
    },
    name: 'Kıvılcım',
    category: 'yan',
    hosting: 'external',
    env: 'device',
    url: 'https://kivilcim.ysfdurak.com/',
    langParam: true,
    isaret: 'Kıvılcım',
    repo: GH + 'kivilcim-zihin-oyunlari',
    tech: ['HTML', 'CSS', 'JavaScript', 'PWA'],
    og: '/img/kivilcim/og.jpg',
    ogEn: '/img/kivilcim/og-en.jpg',
    video: {
      src: '/video/kivilcim-tanitim-tr.mp4',
      poster: '/video/kivilcim-tanitim-tr.webp',
      srcEn: '/video/kivilcim-promo-en.mp4',
      posterEn: '/video/kivilcim-promo-en.webp',
      w: 1080,
      h: 1920,
      caption: {
        tr: '28 saniyede Kıvılcım: Telefonda ve tarayıcıda çalışan, 7 alanda 50 kısa oyunluk bir zihin oyunları uygulaması; eğlence için.',
        en: 'Kıvılcım in 28 seconds: A mind-games app with 50 short games in 7 areas that runs on phones and in the browser; made for fun.',
      },
      loop: {
        src: '/video/kivilcim-dongu-tr.mp4',
        poster: '/video/kivilcim-dongu-tr.webp',
        srcEn: '/video/kivilcim-loop-en.mp4',
        posterEn: '/video/kivilcim-loop-en.webp',
        w: 1280,
        h: 720,
        alt: {
          tr: 'Kıvılcım kısa döngü: bugün, oyun kütüphanesi ve çıkış planı',
          en: 'Kıvılcım short loop: today, game library and exit plan',
        },
      },
    },
    shots: [
      { src: '/img/kivilcim/bugun.webp', srcEn: '/img/kivilcim/bugun-en.webp', w: 1440, h: 900, alt: { tr: 'Bugün: günün üç oyunluk karışımı, haftalık seri ve az oynanan alanlardan öneriler', en: 'Today: the three-game daily mix, the weekly streak and picks from the areas you play least' } },
      { src: '/img/kivilcim/oyun-kutuphanesi.webp', srcEn: '/img/kivilcim/oyun-kutuphanesi-en.webp', w: 1440, h: 900, alt: { tr: 'Oyun kütüphanesi: 50 oyun, alan süzgeçleri ve süre baskısı olmayan Sakin oyunlar', en: 'Game library: 50 games, area filters and calm games without time pressure' } },
      { src: '/img/kivilcim/cikis-plani.webp', srcEn: '/img/kivilcim/cikis-plani-en.webp', w: 1440, h: 900, alt: { tr: 'Çıkış Planı: doğrulanmış parkurda kırmızı araca yol açma; en az hamle sayısı baştan bilinir', en: 'Exit Plan: clear a path for the red car on a verified board; the minimum number of moves is known in advance' } },
      { src: '/img/kivilcim/isaret-avi.webp', srcEn: '/img/kivilcim/isaret-avi-en.webp', w: 1440, h: 900, alt: { tr: 'İşaret Avı: aranan işaretin aynısını yönüne dikkat ederek bulma', en: 'Symbol Hunt: find the exact match of the target symbol, watching its orientation' } },
      { src: '/img/kivilcim/oyun-karti.webp', srcEn: '/img/kivilcim/oyun-karti-en.webp', w: 1440, h: 900, alt: { tr: 'Oyun kartı: üç adımda kurallar, kaydedilmeyen deneme turu ve düzey ayarı', en: 'Game card: the rules in three steps, an unsaved practice round and level settings' } },
    ],
    demo: {
      tr: 'Hesap gerekmez: aç ve günün üç oyunluk karışımına başla ya da kütüphaneden bir oyun seç. Her oyun kaydedilmeyen bir deneme turuyla denenebilir. İlerleme yalnız tarayıcında saklanır; telefona uygulama gibi kurulabilir.',
      en: 'No account needed: open it and start the three-game daily mix, or pick a game from the library. Every game has an unsaved practice round. Progress stays in your browser; it can be installed on a phone like an app. From this page it opens in English; the language can be switched in Game preferences.',
    },
    tr: {
      tagline: `Telefonda ve tarayıcıda çalışan, ${sayiTr('kivilcim-zihin-oyunlari', 'alan')} alanda ${sayiTr('kivilcim-zihin-oyunlari', 'oyun')} kısa oyunluk bir zihin oyunları uygulaması; eğlence için.`,
      problem:
        'Kendi kısa molalarım için başladı: birkaç dakikada biten, reklamsız ve hesap istemeyen, zorluğu oynadıkça bana göre ayarlanan oyunlar istedim. Sonra hafızadan dinlemeye yedi alana ve 50 oyuna büyüdü.',
      solution: [
        `Hafıza, dikkat, işlem, strateji, sözel, uzamsal ve dinleme alanlarında ${sayiTr('kivilcim-zihin-oyunlari', 'oyun')} kısa oyun`,
        'Her oyunda 10 düzey: %85 ve üzeri başarı düzey atlatır, %55’in altı bir düzey geri götürür; ★ %60, ★★ %85, ★★★ %95',
        'Günün üç oyunluk karışımı, haftalık seri, favoriler ve kendi seansını kurma; düzeyin ve yıldızların saklanır',
        'Kaydedilmeyen deneme turu ve süre baskısı olmayan Sakin oyunlar',
        'Türkçe ve İngilizce: sözel oyunlarda her dilin kendi sözcük takımı vardır, sözcükler çevrilmez',
        'Hesap, reklam ve sunucu yok: ilerleme tarayıcıda saklanır, dosyaya yedeklenir; telefona kurulur ve çevrimdışı çalışır (PWA)',
      ],
    },
    en: {
      tagline: `A mind-games app with ${sayiEn('kivilcim-zihin-oyunlari', 'oyun')} short games in ${sayiEn('kivilcim-zihin-oyunlari', 'alan')} areas that runs on phones and in the browser; made for fun.`,
      problem:
        'It started with my own short breaks: I wanted games that end in a few minutes, have no ads or sign-up, and adjust their difficulty as I play. It then grew to 50 games in seven areas, from memory to listening.',
      solution: [
        `${sayiEn('kivilcim-zihin-oyunlari', 'oyun')} short games across memory, attention, arithmetic, strategy, verbal, spatial and listening`,
        '10 levels in every game: 85% or more moves you up, below 55% moves you down; ★ 60%, ★★ 85%, ★★★ 95%',
        'A three-game daily mix, a weekly streak, favourites and your own session; your levels and stars are kept',
        'An unsaved practice round and calm games without time pressure',
        'Turkish and English: the word games have their own word lists in each language instead of translated words',
        'No account, ads or server: progress stays in the browser and backs up to a file; installs on a phone and works offline (PWA)',
      ],
    },
  },
];
// Koruma (hata defteri, 14 Aralık 2026): "Claude'a bağla" kutusu metni projeye özgüdür.
// Bir projenin MCP giriş cümlesinde ya da adımlarında başka bir projenin adı geçerse derleme durur.
for (const p of PROJECTS) {
  if (!p.mcp) continue;
  const metin = [p.mcp.lead.tr, p.mcp.lead.en, p.mcp.steps.tr, p.mcp.steps.en].join(' ');
  for (const q of PROJECTS) {
    if (q === p) continue;
    for (const ad of [q.name, q.nameEn].filter(Boolean) as string[]) {
      if (metin.includes(ad)) throw new Error(`projects.ts → ${p.slug}: MCP kutusunda başka projenin adı geçiyor ("${ad}")`);
    }
  }
}

/** Teknoloji etiketlerinin İngilizce sayfadaki karşılığı (yalnız Türkçe yazılmış olanlar). */
const TECH_EN: Record<string, string> = {
  'Access istemcisi': 'Access client',
  'DAX benzetim motoru': 'DAX emulation engine',
  'Oyun kuramı (Nash dengesi)': 'Game theory (Nash equilibrium)',
  'SQL ayrıştırıcı': 'SQL parser',
  'SQL (6 diyalekt)': 'SQL (6 dialects)',
  'Pyodide (tarayıcıda Python)': 'Pyodide (Python in the browser)',
};
export const techLabel = (t: string, lang: Lang) => (lang === 'en' ? TECH_EN[t] ?? t : t);
/** Sayfanın diline göre proje adı. */
export const projectName = (p: Project, lang: Lang) => (lang === 'en' && p.nameEn ? p.nameEn : p.name);

export const featured = () => PROJECTS.filter((p) => p.featured);
export const byCategory = (c: Category) => PROJECTS.filter((p) => p.category === c);
export const projectPath = (p: Project, lang: Lang) =>
  lang === 'tr' ? `/tr/projeler/${p.slug}/` : `/en/projects/${p.slug}/`;

const withLang = (url: string, p: Project, lang: Lang) => (p.langParam ? `${url}${url.includes('?') ? '&' : '?'}lang=${lang}` : url);
/** Canlı (sunucu) sürüm adresi, sayfanın diline göre. */
export const liveHref = (p: Project, lang: Lang) => (lang === 'en' && p.urlEn ? p.urlEn : withLang(p.url ?? '', p, lang));
/** "Dene" düğmesi: girişsiz deneme adresi varsa o, yoksa canlı sürüm. */
export const tryHref = (p: Project, lang: Lang) => (p.tryUrl ? withLang(p.tryUrl, p, lang) : liveHref(p, lang));
/** Vaka sayfasında sahadan gelen ölçülebilir sonuç var mı (yoksa demo sentetik veriyle etiketlenir). */
export const hasFieldResult = (p: Project) => (p.caseStudy?.tr.results?.length ?? 0) > 0;
