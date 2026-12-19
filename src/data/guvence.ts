// "Nasıl doğrulandı" kartı ve Güvence sayfası: ziyaretçiye teknik terim yerine dört sade soru.
//   Çalışıyor mu? · Güvenli mi? · Kaç kişiyi kaldırır? · Verilerim nerede kalır?
// Kural: her satır yalnız ölçülmüş ya da depoda kanıtı olan şeyi söyler. Ölçülmediyse durum 'sirada'dır
// ve öyle yazılır; tahmini rakam yazılmaz. Teknik ayrıntı proje kartındaki kanıt bağlantısındadır (durum.ts).
//
// Kaynaklar (3 Aralık 2026):
//  - Test sayıları: her deponun CI'daki test komutu bu tarihte yeniden çalıştırıldı; sayı "geçen test" sayısıdır.
//    Windows'a ya da ayrı derlemeye özel, ortamda atlanan testler sayılmadı (Sorgu Haritası 1, Measure Sieve 1).
//  - Güvenlik: araclar/guvenlik/tara.py --audit, 31 depo, bu tarihte tam ve temiz (YÜKSEK/orta bulgu yok,
//    bilinen açıklı bağımlılık yok). Her pazartesi otomatik yinelenir (guvenlik-taramasi.yml).
//  - İvme ve Aday Cloudflare Workers + D1'de (wrangler.jsonc), ortak VPS'te değil → BULUTTA.
//    16 Aralık 2026: adı sayıyla yazılan projelerin testleri main dalında yeniden koşuldu, sayılar ve TEST_GUNU güncellendi.
//    Bu dosya sayının TEK kaynağıdır: başka sayfa ya da veri dosyası sayıyı elle yazmaz, testSayisi(slug) kullanır
//    (scripts/iddialar.test.mjs her PR'da denetler).
//  - Yük: Pusula kendi yuk-testi.yml'iyle 1000 eş zamanlı kullanıcıda ölçüldü (3 Aralık 2026, GitHub makinesi, 512 MB
//    kap): açılış p95 21 ms, kaydetme p95 31 ms, 1 hata → 'gecti'. Emanet: 1000 kişi, p95 53 ms, p99 91 ms, 0 hata (emanet #13).
//    İvme ve Aday: 8 Aralık, yerel workerd, 1000 kişi, 0 sunucu hatası (her deponun docs/YUK_TESTI.md dosyası); canlı demo
//    Cloudflare'de ölçülmedi, metinde yazar. Destek, Diyalog ve Termin'in (MCP) senaryosu var ve gece ortak testinde koşuyor
//    (sablonlar/kurum-paketi/yuk/ortak/projeler.json), sonucu henüz belgelenmedi → 'sirada'. Tarayıcıda çalışan projelerde sunucu hesap yapmaz → 'bilgi'.
// Güncelleme: test sayısı değişince ya da yük testi sonucu gelince ilgili satırı ve TEST_GUNU'nü değiştir.
import type { Lang } from './projects';

export type Sonuc = 'gecti' | 'sirada' | 'bilgi';
export interface Satir { durum: Sonuc; tr: string; en: string; /** Geçen otomatik test sayısı (varsa); Güvence sayfasındaki toplam buradan. */ sayi?: number }
export interface Guvence {
  islev: Satir;
  guvenlik: Satir;
  yuk: Satir;
  /** Verinin nerede durduğu; projenin kendi sayfasında söz verilmemişse yazılmaz. */
  veri?: Satir;
}

export const TEST_GUNU = '2026-12-16';

export const SORU: Record<keyof Guvence, { tr: string; en: string }> = {
  islev: { tr: 'Çalışıyor mu?', en: 'Does it work?' },
  guvenlik: { tr: 'Güvenli mi?', en: 'Is it secure?' },
  yuk: { tr: 'Kaç kişiyi kaldırır?', en: 'How many users can it take?' },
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
  tr: `${typeof n === 'number' ? n + ' otomatik test' : n.dosya + ' test dosyasındaki bütün testler'} geçti; testler her güncellemede yeniden çalışır. ${tr}`,
  en: `${typeof n === 'number' ? n + ' automated tests' : 'All tests in ' + n.dosya + ' test files'} passed; they run again on every update. ${en}`,
});
const GUVENLI = (tr = '', en = ''): Satir => ({
  durum: 'gecti',
  tr: `Haftalık güvenlik taramasından temiz geçti: bağlantı şifreli, tarayıcı korumaları açık, bilinen açığı olan bileşen yok.${tr ? ' ' + tr : ''}`,
  en: `Clean in the weekly security scan: encrypted connection, browser protections on, no components with known vulnerabilities.${en ? ' ' + en : ''}`,
});
const TARAYICIDA: Satir = {
  durum: 'bilgi',
  tr: 'Hesaplar sizin tarayıcınızda yapılır, sunucu yalnız sayfayı verir. Bu yüzden kullanıcı sayısı arttıkça yavaşlamaz.',
  en: 'The work happens in your browser; the server only delivers the page, so it does not slow down as users grow.',
};
const SUNUCUDA: Satir = {
  durum: 'sirada',
  tr: 'Gerçek kullanıcı gibi gezinen senaryosu yazıldı ve gece yük testine eklendi. Ölçülmüş bir sonuç henüz yayımlanmadı; yayımlanınca gerçekçi kullanım ve 1000 kişilik zorlama sonucu burada yazacak.',
  en: 'A scenario that browses like a real user has been written and added to the nightly load test. No measured result has been published yet; realistic usage and the 1,000-user stress result will appear here.',
};
// Cloudflare'deki uygulamalar: ölçüm aynı çalışma zamanının yerel kopyasında yapıldı, canlı adrese yük verilmedi.
const BULUTTA = (tr: string, en: string): Satir => ({
  durum: 'gecti',
  tr: `1000 eş zamanlı kullanıcıyla yerel bir kopyada zorlandı (8 Aralık 2026): ${tr} Canlı demo Cloudflare’ın sunucusuz altyapısında çalışır; orada ayrıca ölçülmedi.`,
  en: `Stress-tested with 1,000 concurrent users on a local copy (8 December 2026): ${en} The live demo runs on Cloudflare’s serverless platform and was not measured there.`,
});
const CIHAZDA = (tr: string, en: string): Satir => ({ durum: 'gecti', tr, en });
const DOSYA_CIKMAZ = CIHAZDA('Hesap gerekmez; dosyalarınız bilgisayarınızdan çıkmaz.', 'No account needed; your files never leave your computer.');

export const GUVENCE: Record<string, Guvence> = {
  'video-zaman-etudu': {
    islev: test(273, 'İstatistikler t/z tabloları ve Excel’in kendi sonuçlarıyla karşılaştırılır; Excel ve PDF raporları Windows’ta elle denendi.', 'Statistics are compared with t/z tables and Excel’s own results; Excel and PDF reports were tried by hand on Windows.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Etütler yalnız tarayıcınızda saklanır; video hiçbir sunucuya yüklenmez.', 'Studies stay in your browser; the video is never uploaded to a server.'),
  },
  'durus-ergonomi-analizi': {
    islev: { durum: 'gecti', tr: 'Her güncellemede iki dilli sayfalar, kod ve çevrimdışı çalışma otomatik denetlenir.', en: 'Every update automatically checks both language versions, the code and offline use.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Video ve fotoğraflar cihazınızdan çıkmaz; eklemler cihazda bulunur.', 'Videos and photos never leave your device; joints are detected on the device.'),
  },
  'destek-merkezi': {
    islev: test(113, '', ''),
    guvenlik: GUVENLI(),
    yuk: SUNUCUDA,
    veri: CIHAZDA('Demoda her ziyaretçinin ayrı alanı var; alan son kullanımdan 3 gün sonra silinir.', 'In the demo each visitor gets a separate space, deleted 3 days after last use.'),
  },
  'ivme-oneri-kaizen': {
    islev: test({ dosya: 32 }, 'Anonim öneri sahibinin ödül ve devir kayıtlarından ortaya çıkmadığı ayrıca denetlenir.', 'Tests also check that an anonymous author cannot be revealed through rewards or transfers.'),
    guvenlik: GUVENLI(),
    yuk: BULUTTA('sunucu hatası yok, girişlerin %95’i 86 ms, liste yenilemelerin %95’i 336 ms içinde.', 'no server errors, 95% of sign-ins within 86 ms and 95% of list refreshes within 336 ms.'),
    veri: CIHAZDA('Demoda her ziyaretçinin ayrı alanı var; veriler her gece silinir, kimseye e-posta gitmez.', 'In the demo each visitor gets a separate space; data is deleted nightly and no email is sent.'),
  },
  pusula: {
    islev: test(176, 'Claude (MCP) üzerinden iş açma ve atama uçtan uca denenir.', 'Creating and assigning tasks through Claude (MCP) is tested end to end.'),
    guvenlik: GUVENLI('Google girişi ve kimin neyi görebileceği ayrıca test edilir.', 'Google sign-in and who can see what are tested separately.'),
    yuk: {
      durum: 'gecti',
      tr: 'Bir ekipte aynı anda çoğu zaman birkaç düzine kişi çalışır. Zorlama testinde 1000 kişi aynı anda kullanırken pano açılışı 21 ms, kaydetme 31 ms içinde (%95), en yoğun aşamada yalnız 1 hata (3 Aralık 2026).',
      en: 'A team usually has a few dozen people working at once. In a stress test with 1,000 people at once, the board opens in 21 ms and saves in 31 ms (95th percentile), with a single error at peak (3 December 2026).',
    },
    veri: CIHAZDA('Demo alanı tümüyle silinir: girişsiz denemede 24 saat, Google ile girişte 7 gün sonra. Gerçek kimseye e-posta gitmez.', 'The demo space is deleted entirely: after 24 hours without sign-in, after 7 days with Google sign-in. No email goes to anyone real.'),
  },
  'aday-atolyesi': {
    islev: test({ dosya: 42 }, 'Adalet denetimi: 20 vaka ve 104 ölçütte tek bir toplam puan üretilmediği doğrulanır.', 'Fairness check: across 20 cases and 104 criteria, no single overall score is produced.'),
    guvenlik: GUVENLI(),
    yuk: BULUTTA('sunucu hatası yok; okumalarda ortanca 72 ms, yoğunluk artarken %95’i 1,9 sn içinde.', 'no server errors; median read 72 ms, 95% within 1.9 s while load was rising.'),
    veri: CIHAZDA('Her ziyaretçi tarayıcısına özel ayrı alanda çalışır; kendi dosyanız yüklenmez, kayıtlar her gece silinir.', 'Each visitor works in a space private to their browser; your own files are not uploaded and records are deleted nightly.'),
  },
  'diyalog-atolyesi': {
    islev: test(53, '', ''),
    guvenlik: GUVENLI(),
    yuk: SUNUCUDA,
  },
  'tesvik-laboratuvari': {
    islev: test(16, 'Varsayım değişince sonucun nasıl oynadığı da test edilir.', 'How results move when an assumption changes is tested too.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri bilgisayarınızdan çıkmaz.', 'No account needed; your data never leaves your computer.'),
  },
  emanet: {
    islev: test(212, 'Risk puanı gerçek bir ServiceNow kaydında ayrı bir hesapla karşılaştırıldı; İngilizce ekranlar tarayıcıyla gezilir.', 'The risk score was compared with a separate calculation on a real ServiceNow log; the English screens are browsed in a real browser.'),
    guvenlik: GUVENLI('Ziyaretçiler birbirinin çağrılarını görmez; Claude bağlantısı (MCP) anahtar ister.', 'Visitors never see each other’s calls; the Claude connection (MCP) requires a key.'),
    yuk: {
      durum: 'gecti',
      tr: 'Bir depoda aynı anda çoğu zaman birkaç düzine kişi kullanır. Sahadaki tıklama sıklığıyla 1000 kişi aynı anda kullanırken hata çıkmadı, yanıtların %95’i 53 ms içinde (3 Aralık 2026). Çok daha sık tıklayan 500 kişide hata yoktu ama %95’i 4,1 sn’ye uzadı.',
      en: 'A warehouse usually has a few dozen people using it at once. With 1,000 people at once clicking as often as they do on site there were no errors and 95% of responses came within 53 ms (3 December 2026). With 500 people clicking far more often there were still no errors, but the 95th percentile rose to 4.1 s.',
    },
    veri: CIHAZDA('Demo verisi kurgusaldır; ilk değişiklikte açılan kopyanız 24 saat sonra silinir. Gerçek çağrı metinleri siteye yüklenmez.', 'Demo data is fictional; the copy opened on your first change is deleted after 24 hours. Real call texts are never uploaded to the site.'),
  },
  'termin-olasiligi': {
    islev: test(39, 'Olasılık hesabı yapan motor ayrıca test edilir.', 'The engine that computes the probabilities is tested separately.'),
    guvenlik: GUVENLI(),
    yuk: {
      durum: 'sirada',
      tr: 'Web arayüzünde hesap tarayıcınızda yapılır. Claude bağlantısında (MCP) hesap sunucuda yapılır; bu yol 1000 eş zamanlı kullanıcıyla henüz ölçülmedi.',
      en: 'In the web app the work happens in your browser. Through the Claude connection (MCP) it runs on the server; that path has not yet been measured with 1,000 concurrent users.',
    },
    veri: CIHAZDA('Proje ve dosya sunucuya gitmez; projeler sizin tarayıcınızda saklanır.', 'Projects and files never go to the server; projects are stored in your browser.'),
  },
  'sirdas-veri-maskeleme': {
    islev: test(168, 'Office dosyalarındaki gizli alanlar dahil bilinen sızıntı yollarına karşı denenir.', 'Tried against known leak paths, including hidden fields in Office files.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri bilgisayarınızdan çıkmaz; araç hiçbir şeyi yapay zekâya göndermez.', 'No account needed; data never leaves your computer and the tool sends nothing to an AI.'),
  },
  kiyas: {
    islev: test(62, 'Baştaki sıfırlar ve Türkçe harfler gibi sık hata çıkaran durumlar denenir.', 'Common trouble spots such as leading zeros and Turkish letters are covered.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: DOSYA_CIKMAZ,
  },
  'sorgu-haritasi': {
    islev: test(90, '12 gerçek Power BI dosyası ve 395 gerçek SQL dosyasında da denendi; erişilebilirlik taramasında sorun çıkmadı.', 'Also tried on 12 real Power BI files and 395 real SQL files; the accessibility scan found no issues.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; sorgunuz bilgisayarınızdan çıkmaz.', 'No account needed; your query never leaves your computer.'),
  },
  'sentetik-veri-atolyesi': {
    islev: test(69, '', ''),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Hesap gerekmez; veri sizin tarayıcınızda üretilir.', 'No account needed; data is generated in your browser.'),
  },
  shiftflow: {
    islev: test(484, 'Excel’e yazma hızı da her güncellemede bir süre sınırına karşı ölçülür.', 'Excel write speed is also measured against a time limit on every update.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Kendi dosyanızı yükleseniz de hesap tarayıcınızda yapılır; dosya hiçbir sunucuya gitmez.', 'Even with your own file, processing happens in your browser; the file never goes to a server.'),
  },
  'butce-sapmasi': {
    islev: test(193, 'Python, Power Query ve Excel makrosu aynı veride kuruşu kuruşuna aynı sonucu verdi (Windows’ta gerçek Excel’de; makronun kendi testi 188/188).', 'Python, Power Query and the Excel macro gave the same result to the cent on the same data (in real Excel on Windows; the macro’s own test 188/188).'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('Demo sentetik veriyle açılır; dosyalar hiçbir yere gönderilmez.', 'The demo opens with synthetic data; files are not sent anywhere.'),
  },
  'measure-sieve': {
    islev: test(122, 'Gerçek Power BI Desktop’ta uçtan uca 10/10 adım geçti; silmeden sonra rakamlar değişmiyor.', 'Passed 10/10 steps end to end in real Power BI Desktop; figures stay the same after removal.'),
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: DOSYA_CIKMAZ,
  },
  kesit: {
    islev: { durum: 'gecti', tr: 'Dört uygulamadaki vaka tek kaynaktan üretilir; kopyalar ve bağlantılar her hafta otomatik denetlenir.', en: 'The case used in four apps is generated from one source; copies and links are checked automatically every week.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('İlerlemeniz yalnız tarayıcınızda saklanır; hesap gerekmez.', 'Your progress stays in your browser; no account needed.'),
  },
  'ingilizce-atolyesi': {
    islev: { durum: 'gecti', tr: 'Sınav, dinleme ve cihaz taşıma ekranları her güncellemede gerçek Chrome’da otomatik denenir.', en: 'Exam, listening and device-transfer screens are tried automatically in real Chrome on every update.' },
    guvenlik: GUVENLI(),
    yuk: TARAYICIDA,
    veri: CIHAZDA('İlerlemeniz yalnız tarayıcınızda saklanır; hesap gerekmez.', 'Your progress stays in your browser; no account needed.'),
  },
  kivilcim: {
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
  guvenlik: { gecti: { tr: 'Tarama temiz', en: 'Scan clean' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
  yuk: { gecti: { tr: '1000 ile zorlandı', en: 'Stress-tested, 1,000' }, sirada: { tr: 'Henüz ölçülmedi', en: 'Not measured yet' }, bilgi: { tr: 'Tarayıcıda çalışır', en: 'Runs in browser' } },
  veri: { gecti: { tr: 'Sözü yazılı', en: 'Stated' }, sirada: { tr: 'Sırada', en: 'Pending' }, bilgi: { tr: '—', en: '—' } },
};

/** Proje kartı kapalıyken görünen tek satır: "66 otomatik test · güvenlik taraması temiz · 1000 kişi: henüz ölçülmedi". */
export const ozetSatiri = (g: Guvence, lang: Lang) => {
  const tr = lang === 'tr';
  const i = g.islev.sayi ? (tr ? `${g.islev.sayi} otomatik test` : `${g.islev.sayi} automated tests`) : tr ? 'Otomatik testler' : 'Automated tests';
  const gv = g.guvenlik.durum === 'gecti' ? (tr ? 'güvenlik taraması temiz' : 'security scan clean') : tr ? 'güvenlik taraması sırada' : 'security scan pending';
  const y = { gecti: tr ? '1000 kişiyle zorlandı' : 'stress-tested with 1,000 users', sirada: tr ? 'yük testi: henüz yapılmadı' : 'load test: not done yet', bilgi: tr ? 'tarayıcıda çalışır' : 'runs in your browser' }[g.yuk.durum];
  return `${i} · ${gv} · ${y}`;
};
