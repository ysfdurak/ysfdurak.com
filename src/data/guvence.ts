// "Nasıl doğrulandı" kartı ve Güvence sayfası: ziyaretçiye teknik terim yerine dört sade soru.
//   Çalışıyor mu? · Güvenli mi? · Kaç kişiyi kaldırır? · Verilerim nerede kalır?
// Kural: her satır yalnız ölçülmüş ya da depoda kanıtı olan şeyi söyler. Ölçülmediyse durum 'sirada'dır
// ve öyle yazılır; tahmini rakam yazılmaz. Teknik ayrıntı proje kartındaki kanıt bağlantısındadır (durum.ts).
//
// Kaynaklar (3 Aralık 2026):
//  - Test sayıları: her deponun CI'daki test komutu bu tarihte yeniden çalıştırıldı; sayı "geçen test" sayısıdır.
//    Windows'a ya da ayrı derlemeye özel, ortamda atlanan testler sayılmadı (Sorgu Haritası 1, Measure Sieve 1).
//  - Güvenlik: araclar/guvenlik/tara.py --audit, 31 depo, 22 Aralık 2026: bilinen açıklı bağımlılık ve YÜKSEK bulgu yok.
//    Tarama artık kalite ve şablon eşitliği notları da çıkarıyor (orta/düşük); bu yüzden "temiz" değil "açık bulunmadı"
//    yazılır. Her pazartesi otomatik yinelenir (guvenlik-taramasi.yml), açık notlar "guvenlik" etiketli issue'da.
//  - İvme ve Aday Cloudflare Workers + D1'de (wrangler.jsonc), ortak VPS'te değil → BULUTTA.
//    22 Aralık 2026: adı sayıyla yazılan projelerin testleri main dalında yeniden koşuldu, sayılar ve TEST_GUNU güncellendi.
//    2 Ocak 2027: aynı projeler main dalında yeniden koşuldu (Linux); ortamda atlananlar sayılmadı (Emanet 68, ShiftFlow 39, Sorgu Haritası 5, Measure Sieve 1).
//    Termin önce derlenmeli (npm run build), Bütçe: python/run_tests.py, İvme: pnpm install + scripts/test.sh.
//    Bu dosya sayının TEK kaynağıdır: başka sayfa ya da veri dosyası sayıyı elle yazmaz, testSayisi(slug) kullanır
//    (scripts/iddialar.test.mjs her PR'da denetler).
//  - Yük: ortak gece testi (ortak-yuk-testi.yml), 20 Aralık 2026, çalışma 50686674302, GitHub makinesi, 1000 kullanıcı; "tek" = yalnız
//    o proje, "komşu" = aynı sunucudaki öteki projeler de yükteyken. %95 ve hata: Pusula 28 ms / 0 (tek); Destek 4 ms tek, 8 ms komşu /
//    34-35 hata (%0,03), demo dolunca verilen ret hata sayılmaz; Diyalog 2-3 ms / 0, yapay zekâ taklit (MODEL_MODE=mock); Emanet
//    68 ms tek, 84 ms komşu / 0; İvme demo 19 ms, kurum 95 ms tek, 139 ms komşu / 0; Termin sayfa 5 ms / 0.
//    Emanet kurum kipi geceden geceye oynuyor. Komşu yükünde ana dal: 323 ms / 0 (50765814224), 1884 ms / %11,1 (50911191261),
//    232 ms / 0, 1082 ms / %1,9, 1824 ms / %8,4, 1693 ms / %7,2 (22 Aralık). Tek iyi ölçüm sonuç sayılmaz, kötüsü yazılır.
//    Termin'in Claude (MCP) yolu 1000 kişiyle ölçülmedi, 'sirada'. Aday: 21 Aralık, kendi iş akışı (yuk-testi.yml, çalışma 50717513047), 10.109 istek, %95 274 ms / 0.
//    Tarayıcıda çalışan projelerde sunucu hesap yapmaz → 'bilgi'.
//  - Kullanıcı gibi deneme: 22 Aralık gecesi statik-ajan 50953726688 (18 site) + İngilizce Atölyesi 50911191261; sunucu projeleri
//    aynı gece testinde; Pusula 50906498790; Aday 50717513047 (21 Aralık). Hepsinde kritik/yüksek bulgu 0.
// Güncelleme: test sayısı değişince ya da yük testi sonucu gelince ilgili satırı ve TEST_GUNU'nü değiştir.
import type { Lang } from './projects';

export type Sonuc = 'gecti' | 'sirada' | 'bilgi';
export interface Satir { durum: Sonuc; tr: string; en: string; /** Geçen otomatik test sayısı (varsa); Güvence sayfasındaki toplam buradan. */ sayi?: number; /** Geçen testlerin dosya sayısı (sayı yerine dosya sayılan projeler). */ dosya?: number; /** 1000 kişilik yük ölçümü; liste ve cümle aynı sayılardan yazılır. */ olcum?: Olcum }
export interface Olcum {
  /** Yanıtların %95'inin içinde kaldığı süre (ms). */
  ms: number;
  /** Hata sayısı ve toplam istek; hata yoksa yazılmaz. */
  hata?: { sayi: number; istek: number };
  gun: string;
}
export interface Guvence {
  islev: Satir;
  guvenlik: Satir;
  yuk: Satir;
  /** Gerçek kullanıcı gibi gezen deneme programının son sonucu (statik-ajan.yml, ortak-yuk-testi.yml, Pusula ve Aday'da kendi iş akışı). */
  deneme: Satir;
  /** Verinin nerede durduğu; projenin kendi sayfasında söz verilmemişse yazılmaz. */
  veri?: Satir;
}

export const TEST_GUNU = '2027-01-02';
/** Güvenlik taramasının sitede anlatılan son sonucu (bilinen açık yok) hangi güne ait. */
export const TARAMA_GUNU = '2026-12-22';

export const SORU: Record<keyof Guvence, { tr: string; en: string }> = {
  islev: { tr: 'Çalışıyor mu?', en: 'Does it work?' },
  guvenlik: { tr: 'Güvenli mi?', en: 'Is it secure?' },
  yuk: { tr: 'Kaç kişiyi kaldırır?', en: 'How many users can it take?' },
  deneme: { tr: 'Gerçek kullanıcı gibi deneniyor mu?', en: 'Is it tried like a real user?' },
  veri: { tr: 'Verilerim nerede kalır?', en: 'Where does my data stay?' },
};

export const SONUC_LABEL: Record<Sonuc, { tr: string; en: string }> = {
  gecti: { tr: 'Doğrulandı', en: 'Verified' },
  sirada: { tr: 'Sırada', en: 'Pending' },
  bilgi: { tr: 'Gerekmiyor', en: 'Not needed' },
};

// --- Ortak cümleler
const test = (n: number | { dosya: number }, tr: string, en: string): Satir => ({
  durum: 'gecti',
  sayi: typeof n === 'number' ? n : undefined,
  dosya: typeof n === 'number' ? undefined : n.dosya,
  tr: `${typeof n === 'number' ? n + ' otomatik test' : n.dosya + ' test dosyasındaki bütün testler'} geçti; testler her güncellemede yeniden çalışır. ${tr}`,
  en: `${typeof n === 'number' ? n + ' automated tests' : 'All tests in ' + n.dosya + ' test files'} passed; they run again on every update. ${en}`,
});
const GUVENLI = (tr = '', en = ''): Satir => ({
  durum: 'gecti',
  tr: `Haftalık güvenlik taramasında açık bulunmadı: bağlantı şifreli, tarayıcı korumaları açık, bilinen açığı olan bileşen yok.${tr ? ' ' + tr : ''}`,
  en: `No vulnerability found in the weekly security scan: encrypted connection, browser protections on, no components with known vulnerabilities.${en ? ' ' + en : ''}`,
});
const TARAYICIDA: Satir = {
  durum: 'bilgi',
  tr: 'Hesaplar sizin tarayıcınızda yapılır, sunucu yalnız sayfayı verir. Bu yüzden kullanıcı sayısı arttıkça yavaşlamaz.',
  en: 'The work happens in your browser; the server only delivers the page, so it does not slow down as users grow.',
};
/** Süre: 1 saniyenin altı ms, üstü sn. */
export const sureYaz = (ms: number, lang: Lang) =>
  ms < 1000 ? `${ms} ms` : `${(ms / 1000).toLocaleString(lang === 'tr' ? 'tr-TR' : 'en-GB')} ${lang === 'tr' ? 'sn' : 's'}`;
const binlik = (x: number, lang: Lang) => x.toLocaleString(lang === 'tr' ? 'tr-TR' : 'en-GB');
const YUK = (o: Omit<Olcum, 'gun'>, tr: string, en: string): Satir => ({
  durum: 'gecti',
  olcum: { ...o, gun: '2026-12-20' },
  tr: `1000 kişi aynı anda gerçek kullanıcı gibi gezerken ölçüldü (20 Aralık 2026): yanıtların %95’i ${sureYaz(o.ms, 'tr')} içinde, ${o.hata ? `${binlik(o.hata.istek, 'tr')} istekte ${o.hata.sayi} hata` : 'hata yok'}. ${tr}`,
  en: `Measured with 1,000 people browsing at once like real users (20 December 2026): 95% of responses within ${sureYaz(o.ms, 'en')}, ${o.hata ? `${o.hata.sayi} errors in ${binlik(o.hata.istek, 'en')} requests` : 'no errors'}. ${en}`,
});
// Cloudflare'deki uygulamalar: ölçüm aynı çalışma zamanının yerel kopyasında yapıldı, canlı adrese yük verilmedi.
const BULUTTA = (o: Olcum, gunTr: string, gunEn: string, tr: string, en: string): Satir => ({
  durum: 'gecti',
  olcum: o,
  tr: `1000 eş zamanlı kullanıcıyla yerel bir kopyada zorlandı (${gunTr}): yanıtların %95’i ${sureYaz(o.ms, 'tr')} içinde, ${tr} Canlı demo Cloudflare’ın sunucusuz altyapısında çalışır; orada ayrıca ölçülmedi.`,
  en: `Stress-tested with 1,000 concurrent users on a local copy (${gunEn}): 95% of responses within ${sureYaz(o.ms, 'en')}, ${en} The live demo runs on Cloudflare’s serverless platform and was not measured there.`,
});
const CIHAZDA = (tr: string, en: string): Satir => ({ durum: 'gecti', tr, en });
const DOSYA_CIKMAZ = CIHAZDA('Hesap gerekmez; dosyalarınız bilgisayarınızdan çıkmaz.', 'No account needed; your files never leave your computer.');

/** Gece denemesinin son sonucu: kritik ya da yüksek bulgu yok. Bulgu çıkarsa ilgili projede ayrı cümle yazılır. */
const DENEME = (gunTr: string, gunEn: string, tr = '', en = ''): Satir => ({
  durum: 'gecti',
  tr: `Kendi kendine çalışan bir deneme programı ekranları telefonda ve bilgisayarda insan gibi gezer. Son denemede (${gunTr}) ciddi bir sorun çıkmadı.${tr ? ' ' + tr : ''}`,
  en: `An automated tester browses the screens on phone and desktop the way a person would. The latest run (${gunEn}) found no serious problem.${en ? ' ' + en : ''}`,
});
const DENENDI = DENEME('22 Aralık 2026', '22 December 2026');

export const GUVENCE: Record<string, Guvence> = {
  'video-zaman-etudu': {
    deneme: DENENDI,
    islev: test(407, 'İstatistikler t/z tabloları ve Excel’in kendi sonuçlarıyla karşılaştırılır; Excel ve PDF raporları Windows’ta elle denendi.', 'Statistics are compared with t/z tables and Excel’s own results; Excel and PDF reports were tried by hand on Windows.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Etütler yalnız tarayıcınızda saklanır; video hiçbir sunucuya yüklenmez.', 'Studies stay in your browser; the video is never uploaded to a server.'),
  },
  'durus-ergonomi-analizi': {
    deneme: DENENDI,
    islev: { durum: 'gecti', tr: 'Her güncellemede iki dilli sayfalar, kod ve çevrimdışı çalışma otomatik denetlenir.', en: 'Every update automatically checks both language versions, the code and offline use.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Video ve fotoğraflar cihazınızdan çıkmaz; eklemler cihazda bulunur.', 'Videos and photos never leave your device; joints are detected on the device.'),
  },
  'destek-merkezi': {
    deneme: DENENDI,
    islev: test(221, '', ''),
    guvenlik: GUVENLI(),
    yuk: YUK({ ms: 8, hata: { sayi: 35, istek: 112316 } }, 'Aynı sunucudaki öteki projeler de yükteydi. Demoda aynı anda en çok 200 ayrı alan açılır, fazlası “dolu” iletisi görür.', 'The other projects on the same server were also under load. The demo opens at most 200 separate spaces at once; beyond that, visitors see a “full” message.'),
    veri: CIHAZDA('Demoda her ziyaretçinin ayrı alanı var; alan son kullanımdan 3 gün sonra silinir.', 'In the demo each visitor gets a separate space, deleted 3 days after last use.'),
  },
  'ivme-oneri-kaizen': {
    deneme: DENENDI,
    islev: test({ dosya: 76 }, 'Anonim öneri sahibinin ödül ve devir kayıtlarından ortaya çıkmadığı ayrıca denetlenir.', 'Tests also check that an anonymous author cannot be revealed through rewards or transfers.'),
    guvenlik: GUVENLI(),
    yuk: YUK({ ms: 19 }, 'Herkesin girişli olduğu kurum kurulumunda bu süre 0,1 saniyedir. Ölçüm kurulum paketinin kopyasında yapıldı; canlı demo Cloudflare’ın sunucusuz altyapısında çalışır, orada ayrıca ölçülmedi.', 'In a company install with everyone signed in it is 0.1 seconds. This was measured on a copy of the install package; the live demo runs on Cloudflare’s serverless platform and was not measured there.'),
  },
  pusula: {
    deneme: DENENDI,
    islev: test(258, 'Claude (MCP) üzerinden iş açma ve atama uçtan uca denenir.', 'Creating and assigning tasks through Claude (MCP) is tested end to end.'),
    guvenlik: GUVENLI('Google girişi ve kimin neyi görebileceği ayrıca test edilir.', 'Google sign-in and who can see what are tested separately.'),
    yuk: YUK({ ms: 28 }, 'Bir ekipte aynı anda çoğu zaman birkaç düzine kişi çalışır.', 'A team usually has a few dozen people working at once.'),
    veri: CIHAZDA('Demo alanı tümüyle silinir: girişsiz denemede 24 saat, Google ile girişte 7 gün sonra. Gerçek kimseye e-posta gitmez.', 'The demo space is deleted entirely: after 24 hours without sign-in, after 7 days with Google sign-in. No email goes to anyone real.'),
  },
  'aday-atolyesi': {
    deneme: DENEME('21 Aralık 2026', '21 December 2026'),
    islev: test({ dosya: 60 }, 'Adalet denetimi: 20 vaka ve 104 ölçütte tek bir toplam puan üretilmediği doğrulanır.', 'Fairness check: across 20 cases and 104 criteria, no single overall score is produced.'),
    guvenlik: GUVENLI(),
    yuk: BULUTTA({ ms: 274, gun: '2026-12-21' }, '21 Aralık 2026', '21 December 2026', 'hata yok.', 'no errors.'),
    veri: CIHAZDA('Her ziyaretçi tarayıcısına özel ayrı alanda çalışır; kendi dosyanız yüklenmez, kayıtlar her gece silinir.', 'Each visitor works in a space private to their browser; your own files are not uploaded and records are deleted nightly.'),
  },
  'diyalog-atolyesi': {
    deneme: DENENDI,
    islev: test(91, '', ''),
    guvenlik: GUVENLI(),
    yuk: YUK({ ms: 3 }, 'Yapay zekânın yanıt süresi bu ölçüme dahil değildir; aynı anda en çok 500 konuşma açık olabilir.', 'The AI’s own response time is not included; at most 500 conversations can be open at once.'),
  },
  'tesvik-laboratuvari': {
    deneme: DENENDI,
    islev: test(59, 'Varsayım değişince sonucun nasıl oynadığı da test edilir.', 'How results move when an assumption changes is tested too.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri bilgisayarınızdan çıkmaz.', 'No account needed; your data never leaves your computer.'),
  },
  emanet: {
    deneme: DENENDI,
    islev: test(507, 'Risk puanı gerçek bir ServiceNow kaydında ayrı bir hesapla karşılaştırıldı; İngilizce ekranlar tarayıcıyla gezilir.', 'The risk score was compared with a separate calculation on a real ServiceNow log; the English screens are browsed in a real browser.'),
    guvenlik: GUVENLI('Ziyaretçiler birbirinin çağrılarını görmez; Claude bağlantısı (MCP) anahtar ister.', 'Visitors never see each other’s calls; the Claude connection (MCP) requires a key.'),
    yuk: YUK({ ms: 84 }, 'Aynı sunucudaki öteki projeler de yükteydi. Herkesin şifreyle girdiği kurum kurulumu bu koşulda henüz yeterli değil: 21 Aralık gecesinde isteklerin %11’i hata verdi; üzerinde çalışılıyor.', 'The other projects on the same server were also under load. A company install where everyone signs in with a password is not good enough yet under these conditions: on the night of 21 December, 11% of requests failed; this is being worked on.'),
    veri: CIHAZDA('Demo verisi kurgusaldır; ilk değişiklikte açılan kopyanız 24 saat sonra silinir. Gerçek çağrı metinleri siteye yüklenmez.', 'Demo data is fictional; the copy opened on your first change is deleted after 24 hours. Real call texts are never uploaded to the site.'),
  },
  'termin-olasiligi': {
    deneme: DENENDI,
    islev: test(121, 'Olasılık hesabı yapan motor ayrıca test edilir.', 'The engine that computes the probabilities is tested separately.'),
    guvenlik: GUVENLI(),
    yuk: {
      durum: 'sirada',
      tr: 'Web arayüzünde hesap tarayıcınızda yapılır. Claude bağlantısında (MCP) hesap sunucuda yapılır; bu yol 1000 eş zamanlı kullanıcıyla henüz ölçülmedi.',
      en: 'In the web app the work happens in your browser. Through the Claude connection (MCP) it runs on the server; that path has not yet been measured with 1,000 concurrent users.',
    },
    veri: CIHAZDA('Proje ve dosya sunucuya gitmez; projeler sizin tarayıcınızda saklanır.', 'Projects and files never go to the server; projects are stored in your browser.'),
  },
  'sirdas-veri-maskeleme': {
    deneme: DENENDI,
    islev: test(347, 'Office dosyalarındaki gizli alanlar dahil bilinen sızıntı yollarına karşı denenir.', 'Tried against known leak paths, including hidden fields in Office files.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri bilgisayarınızdan çıkmaz; araç hiçbir şeyi yapay zekâya göndermez.', 'No account needed; data never leaves your computer and the tool sends nothing to an AI.'),
  },
  kiyas: {
    deneme: DENENDI,
    islev: test(307, 'Baştaki sıfırlar ve Türkçe harfler gibi sık hata çıkaran durumlar denenir.', 'Common trouble spots such as leading zeros and Turkish letters are covered.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: DOSYA_CIKMAZ,
  },
  'sorgu-haritasi': {
    deneme: DENENDI,
    islev: test(1159, '12 gerçek Power BI dosyası ve 395 gerçek SQL dosyasında da denendi; erişilebilirlik taramasında sorun çıkmadı.', 'Also tried on 12 real Power BI files and 395 real SQL files; the accessibility scan found no issues.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; sorgunuz bilgisayarınızdan çıkmaz.', 'No account needed; your query never leaves your computer.'),
  },
  'sentetik-veri-atolyesi': {
    deneme: DENENDI,
    islev: test(93, '', ''),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri sizin tarayıcınızda üretilir.', 'No account needed; data is generated in your browser.'),
  },
  shiftflow: {
    deneme: DENEME('22 Aralık 2026', '22 December 2026', 'Bilinen eksik: 25 MB’lık dosya, satır sınırı yüzünden reddedilmeden önce sayfayı 10 saniyeden uzun donduruyor.', 'Known gap: a 25 MB file freezes the page for over 10 seconds before it is rejected by the row limit.'),
    islev: test(956, 'Excel’e yazma hızı da her güncellemede bir süre sınırına karşı ölçülür.', 'Excel write speed is also measured against a time limit on every update.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Kendi dosyanızı yükleseniz de hesap tarayıcınızda yapılır; dosya hiçbir sunucuya gitmez.', 'Even with your own file, processing happens in your browser; the file never goes to a server.'),
  },
  'butce-sapmasi': {
    deneme: DENENDI,
    islev: test(290, 'Python, Power Query ve Excel makrosu aynı veride kuruşu kuruşuna aynı sonucu verdi (Windows’ta gerçek Excel’de; makronun kendi testi 188/188).', 'Python, Power Query and the Excel macro gave the same result to the cent on the same data (in real Excel on Windows; the macro’s own test 188/188).'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Demo sentetik veriyle açılır; dosyalar hiçbir yere gönderilmez.', 'The demo opens with synthetic data; files are not sent anywhere.'),
  },
  'measure-sieve': {
    deneme: DENENDI,
    islev: test(397, 'Gerçek Power BI Desktop’ta uçtan uca 10/10 adım geçti; silmeden sonra rakamlar değişmiyor.', 'Passed 10/10 steps end to end in real Power BI Desktop; figures stay the same after removal.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: DOSYA_CIKMAZ,
  },
  kesit: {
    deneme: DENENDI,
    islev: { durum: 'gecti', tr: 'Dört uygulamadaki vaka tek kaynaktan üretilir; kopyalar ve bağlantılar her hafta otomatik denetlenir.', en: 'The case used in four apps is generated from one source; copies and links are checked automatically every week.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('İlerlemeniz yalnız tarayıcınızda saklanır; hesap gerekmez.', 'Your progress stays in your browser; no account needed.'),
  },
  'ingilizce-atolyesi': {
    deneme: DENENDI,
    islev: { durum: 'gecti', tr: 'Sınav, dinleme ve cihaz taşıma ekranları her güncellemede gerçek Chrome’da otomatik denenir.', en: 'Exam, listening and device-transfer screens are tried automatically in real Chrome on every update.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('İlerlemeniz yalnız tarayıcınızda saklanır; hesap gerekmez.', 'Your progress stays in your browser; no account needed.'),
  },
  kivilcim: {
    deneme: DENENDI,
    islev: { durum: 'gecti', tr: '50 oyunun hepsi her güncellemede gerçek Chrome’da açılıp erişilebilirlik için taranır; gece ajanı telefon ve masaüstünde gezer.', en: 'All 50 games are opened in real Chrome and scanned for accessibility on every update; a nightly agent browses on phone and desktop.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('İlerlemeniz yalnız tarayıcınızda saklanır; hesap gerekmez.', 'Your progress stays in your browser; no account needed.'),
  },
};

export const guvenceBul = (slug: string): Guvence | undefined => GUVENCE[slug];
/** Geçen test sayısı; metinlerde sayı elle yazılmaz (ana sayfa 22, proje sayfası 43 diyordu). Kayıt yoksa derleme durur. */
export const testSayisi = (slug: string): number => {
  const n = GUVENCE[slug]?.islev.sayi;
  if (!n) throw new Error(`guvence.ts → ${slug}: test sayısı yok`);
  return n;
};
export const satirlar = (g: Guvence) => (Object.keys(SORU) as (keyof Guvence)[]).filter((k) => g[k]).map((k) => ({ k, s: g[k] as Satir }));
export const metin = (s: Satir, lang: Lang) => s[lang].trim();

/** Kısa hücre metni (Güvence tablosu). */
export const KISA: Record<keyof Guvence, Record<Sonuc, { tr: string; en: string }>> = {
  islev: { gecti: { tr: 'Testler geçti', en: 'Tests pass' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
  guvenlik: { gecti: { tr: 'Açık bulunmadı', en: 'No vulnerability found' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
  yuk: { gecti: { tr: '1000 ile zorlandı', en: 'Stress-tested, 1,000' }, sirada: { tr: 'Henüz ölçülmedi', en: 'Not measured yet' }, bilgi: { tr: 'Tarayıcıda çalışır', en: 'Runs in browser' } },
  deneme: { gecti: { tr: 'Her gece denenir', en: 'Tried every night' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
  veri: { gecti: { tr: 'Sözü yazılı', en: 'Stated' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
};

/** Proje kartı kapalıyken görünen tek satır: "66 otomatik test · güvenlik taramasında açık yok · 1000 kişi: henüz ölçülmedi". */
export const ozetSatiri = (g: Guvence, lang: Lang) => {
  const tr = lang === 'tr';
  const i = g.islev.sayi ? (tr ? `${g.islev.sayi} otomatik test` : `${g.islev.sayi} automated tests`) : tr ? 'Otomatik testler' : 'Automated tests';
  const gv = g.guvenlik.durum === 'gecti' ? (tr ? 'güvenlik taramasında açık yok' : 'no known vulnerabilities') : tr ? 'güvenlik taraması sırada' : 'security scan pending';
  const y = { gecti: tr ? '1000 kişiyle zorlandı' : 'stress-tested with 1,000 users', sirada: tr ? 'yük testi: henüz yapılmadı' : 'load test: not done yet', bilgi: tr ? 'tarayıcıda çalışır' : 'runs in your browser' }[g.yuk.durum];
  return `${i} · ${gv} · ${y}`;
};
