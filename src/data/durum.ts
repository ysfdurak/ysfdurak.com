// Proje durum kartı (denetim GH-037): her projede aşama, son doğrulama tarihi, kanıt bağlantısı ve bilinen sınır.
// Kural: "çalışıyor/doğrulandı" iddiası yalnız `kanit` bağlantısında gösterilen kadardır. Tarih, o kanıtın
// en son elle ya da CI ile gözden geçirildiği gündür; 120 günden eskiyse `scripts/durum-kontrolu.mjs` PR'ı durdurur.
// Güncelleme: projede yeni sürüm/denetim olunca `dogrulama` tarihini ve gerekirse `sinir` metnini değiştir.
import type { Lang } from './projects';

export type Asama = 'canli' | 'demo' | 'gelistirme';
export interface Durum {
  asama: Asama;
  /** Son doğrulama günü (YYYY-MM-DD). */
  dogrulama: string;
  /** Nasıl doğrulandı: kısa. */
  nasil: { tr: string; en: string };
  kanit: { url: string; label: { tr: string; en: string } };
  /** Bilinen sınır: ziyaretçinin bilmesi gereken, henüz doğrulanmamış ya da kapsam dışı olan kısım. */
  sinir: { tr: string; en: string };
}

export const ASAMA_LABEL: Record<Asama, { tr: string; en: string }> = {
  canli: { tr: 'Canlı', en: 'Live' },
  demo: { tr: 'Canlı demo (örnek veri)', en: 'Live demo (sample data)' },
  gelistirme: { tr: 'Geliştiriliyor', en: 'In development' },
};

const GH = 'https://github.com/ysfdurak/';
const CI = (r: string) => ({ url: `${GH}${r}/actions`, label: { tr: 'Otomatik test çalıştırmaları (GitHub Actions)', en: 'Automated test runs (GitHub Actions)' } });
const DENETIM = '2026-12-01';
const ORTAK = { tr: 'Denetim kaydıyla yeniden gözden geçirildi; testler her gönderimde çalışır.', en: 'Re-reviewed against the audit log; tests run on every push.' };

export const DURUM: Record<string, Durum> = {
  'video-zaman-etudu': { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'İstatistik hesapları bağımsız referans değerlerle (t/z tabloları, Excel PERCENTILE.INC) test edilir.', en: 'Statistics are tested against independent reference values (t/z tables, Excel PERCENTILE.INC).' }, kanit: CI('video-zaman-etudu'), sinir: { tr: 'Windows sürümünün Excel/PDF dışa aktarımı bu sürümde Windows’ta elle yeniden denenmedi; yöntem seçimi bir iş etüdü uzmanınca incelenmedi.', en: 'The Windows build’s Excel/PDF export was not re-tested by hand on Windows for this version; method choices have not been reviewed by a work-study expert.' } },
  'durus-ergonomi-analizi': { asama: 'demo', dogrulama: DENETIM, nasil: ORTAK, kanit: CI('durus-ergonomi'), sinir: { tr: 'Videodan poz tahmini yardımcıdır, ölçüm değildir; puanlar ergonomi uzmanınca doğrulanmadı. PDF raporda bu sınır yazılıdır.', en: 'Pose estimation from video is an aid, not a measurement; scores have not been validated by an ergonomics expert. The PDF report states this limit.' } },
  'destek-merkezi': { asama: 'demo', dogrulama: DENETIM, nasil: ORTAK, kanit: CI('destek-merkezi'), sinir: { tr: 'Gerçek bir kurumda pilot yapılmadı; Access istemcisi Windows’ta elle denenmelidir.', en: 'No pilot in a real organization; the Access client needs a manual test on Windows.' } },
  'ivme-oneri-kaizen': { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Anonim öneri sahibinin ödül ve devir kayıtlarından sızmadığı ve ödül kural izinin korunduğu test edilir.', en: 'Tests check that an anonymous author does not leak through rewards or transfers and that the reward-rule trail is kept.' }, kanit: CI('ivme-oneri-kaizen'), sinir: { tr: 'Gerçek bir kurumda pilot yapılmadı; ödül kuralları örnektir.', en: 'No pilot in a real organization; reward rules are examples.' } },
  pusula: { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Google girişi imza ve anahtar dönüşüyle, yetki matrisi olumsuz testlerle denetlenir.', en: 'Google sign-in is checked with signature and key rotation; the permission matrix with negative tests.' }, kanit: { url: GH + 'pusula-is-takip/blob/main/tests/server/mcp.test.js', label: { tr: 'Uçtan uca MCP testi', en: 'End-to-end MCP test' } }, sinir: { tr: 'Gerçek bir ekiple pilot kullanım yapılmadı.', en: 'No pilot with a real team yet.' } },
  'aday-atolyesi': { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Doğrulama raporu sürümle birlikte üretilir; adalet denetimi CI’da çalışır.', en: 'A verification report is generated with each release; a fairness check runs in CI.' }, kanit: { url: GH + 'aday_atolyesi/blob/main/docs/VERIFICATION.md', label: { tr: 'Doğrulama raporu', en: 'Verification report' } }, sinir: { tr: 'Geri bildirim kural temellidir; insan mülakatçının değerlendirmesinin yerine geçmez.', en: 'Feedback is rule-based; it does not replace a human interviewer’s judgement.' } },
  'diyalog-atolyesi': { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Her raporda değerlendirici modelin ve istem setinin sürümü yazılır; sürüm değişince değerlendirme seti yeniden çalışır.', en: 'Each report records the evaluator model and prompt-set version; the evaluation set reruns when it changes.' }, kanit: CI('diyalog-atolyesi'), sinir: { tr: 'Değerlendirmeler bir iletişim uzmanının puanladığı setle henüz karşılaştırılmadı.', en: 'Evaluations have not yet been compared with a set scored by a communication expert.' } },
  'tesvik-laboratuvari': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Her sonuçla birlikte varsayım duyarlılığı gösterilir ve test edilir.', en: 'Assumption sensitivity is shown and tested with every result.' }, kanit: CI('tesvik-laboratuvari'), sinir: { tr: 'Varsayımlar örnektir; mevzuat değişikliklerini kendiliğinden izlemez.', en: 'Assumptions are examples; it does not track regulation changes on its own.' } },
  'termin-olasiligi': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Tahmin sapma göstergesiyle birlikte verilir; Monte Carlo motoru testlidir.', en: 'Forecasts come with a calibration indicator; the Monte Carlo engine is tested.' }, kanit: CI('termin-olasiligi'), sinir: { tr: 'Sonuç girilen süre tahminleri kadar iyidir; geçmiş proje verisiyle kalibre edilmedi.', en: 'Results are only as good as the duration estimates entered; not calibrated on past project data.' } },
  'sirdas-veri-maskeleme': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Office dosyalarında öznitelik, belge değişkeni ve özel özellik sızıntılarını içeren bir korpusa karşı test edilir.', en: 'Tested against a leak corpus covering attributes, document variables and custom properties in Office files.' }, kanit: CI('sirdas'), sinir: { tr: 'Bilinen sızıntı yollarına karşı test edilir, her belge türü için garanti değildir; göndermeden önce son göz kontrolü önerilir.', en: 'Tested against known leak paths, not guaranteed for every document type; a final visual check before sending is advised.' } },
  kiyas: { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Baştaki sıfırlar ve Türkçe büyük/küçük harf anahtarları sınır durum testleriyle denetlenir.', en: 'Leading zeros and Turkish case-insensitive keys are covered by edge-case tests.' }, kanit: CI('kiyas'), sinir: { tr: 'Tarayıcıda çalışır; çok büyük dosyalarda bellek sınırı vardır.', en: 'Runs in the browser; very large files hit memory limits.' } },
  'sorgu-haritasi': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Destek matrisi belgelidir; desteklenmeyen sözdiziminde sessiz kalmak yerine uyarı verir.', en: 'The support matrix is documented; unsupported syntax produces a warning instead of silence.' }, kanit: { url: GH + 'sorgu-haritasi/blob/main/docs/DESTEK_MATRISI.md', label: { tr: 'Destek matrisi', en: 'Support matrix' } }, sinir: { tr: 'Gerçek bir BigQuery sunucusundaki sorgularla doğrulanmadı.', en: 'Not validated against queries on a real BigQuery server.' } },
  'sentetik-veri-atolyesi': { asama: 'canli', dogrulama: DENETIM, nasil: ORTAK, kanit: CI('sentetik-veri-atolyesi'), sinir: { tr: 'Üretilen veri sentetiktir; gerçek bir kurumun dağılımlarını temsil iddiası yoktur.', en: 'Generated data is synthetic; it makes no claim to represent a real organization’s distributions.' } },
  shiftflow: { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Excel yazma süresi performans bütçesiyle CI’da ölçülür.', en: 'Excel write time is measured in CI against a performance budget.' }, kanit: CI('ShiftFlow'), sinir: { tr: 'Windows paketi bu sürümde Windows’ta elle yeniden denenmedi; tarayıcı demosu masaüstü sürümünün alt kümesidir.', en: 'The Windows package was not re-tested by hand on Windows for this version; the browser demo is a subset of the desktop app.' } },
  'butce-sapmasi': { asama: 'demo', dogrulama: DENETIM, nasil: { tr: 'Python, Power Query ve Excel makrosu aynı veride kuruşu kuruşuna karşılaştırılır.', en: 'Python, Power Query and the Excel macro are compared to the cent on the same data.' }, kanit: { url: GH + 'butce-sapmasi-rapor-otomasyonu/blob/main/docs/DOGRULAMA.md', label: { tr: 'Doğrulama belgesi', en: 'Verification document' } }, sinir: { tr: 'Gerçek kurum verisiyle pilot yapılmadı; VBA sürümü her değişiklikte Windows’ta elle denenmelidir.', en: 'No pilot with real company data; the VBA version needs a manual Windows test after each change.' } },
  'measure-sieve': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Bağımlılık zinciri ve bağımlılık güvenliği testleri her gönderimde çalışır.', en: 'Dependency-chain and dependency-safety tests run on every push.' }, kanit: CI('measure-sieve'), sinir: { tr: 'Silme kararı listeye değil, modelin yedeklenmiş kopyasında yapılan teste dayanmalıdır.', en: 'Deletion decisions should rest on a test in a backed-up copy of the model, not on the list alone.' } },
  kesit: { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'Dört uygulamaya yayılan depo vakası tek kaynaktan üretilir; kopyalar ve bağlantılar haftalık denetlenir.', en: 'The warehouse case spanning four apps is generated from one source; copies and links are checked weekly.' }, kanit: { url: 'https://github.com/ysfdurak/ysfdurak.github.io/blob/main/vaka/depo-kaynak/README.md', label: { tr: 'Vaka kaynağı ve doğrulama', en: 'Case source and verification' } }, sinir: { tr: 'Power BI dersleri tarayıcıdaki benzetim motoruyla çalışır, gerçek Power BI Desktop değildir.', en: 'Power BI lessons run on an in-browser simulation engine, not real Power BI Desktop.' } },
  'ingilizce-atolyesi': { asama: 'canli', dogrulama: DENETIM, nasil: { tr: 'CEFR düzeyleri örneklem incelemesiyle denetlenir; inceleme listesi depodadır.', en: 'CEFR levels are checked by sample review; the review list is in the repository.' }, kanit: { url: GH + 'ingilizce-ogrenme-atolyesi/blob/main/docs/CEFR_INCELEME.md', label: { tr: 'CEFR örneklem incelemesi', en: 'CEFR sample review' } }, sinir: { tr: 'Düzey etiketleri bir İngilizce öğretmeninin onayını bekliyor.', en: 'Level labels are awaiting review by an English teacher.' } },
};

export const durumBul = (slug: string): Durum | undefined => DURUM[slug];

export function tarihYaz(iso: string, lang: Lang): string {
  return new Date(iso + 'T12:00:00Z').toLocaleDateString(lang === 'tr' ? 'tr-TR' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}
