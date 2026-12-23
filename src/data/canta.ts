// Rapor Çantası: raporla çalışan beş araç tek sayfada ve listelerde tek kartta (kullanıcı kararı, 23 Aralık 2026).
// Araçların kendi proje sayfaları durur (aramadan gelen onlara gelir); yalnız kart listelerinde birleşirler.
import { PROJECTS, type Lang, type Project } from './projects';

interface Metin { soru: string; metin: string; not: string }
export interface CantaAraci extends Record<Lang, Metin> { slug: string; gorsel: string }

export const CANTA_YOL: Record<Lang, string> = { tr: '/tr/rapor-cantasi/', en: '/en/report-toolkit/' };
export const CANTA_AD: Record<Lang, string> = { tr: 'Rapor Çantası', en: 'Report Toolkit' };

export const CANTA: CantaAraci[] = [
  {
    slug: 'measure-sieve', gorsel: '/img/measure-sieve/sonuc',
    tr: { soru: 'Power BI raporumda neyi silebilirim?', metin: 'Kullanılmayan ölçü, sütun ve tabloları nedeniyle birlikte bulur. Temizlenmiş kopyayı ayrı dosya olarak verir ve aslıyla karşılaştırır.', not: 'PBIX, PBIT ve PBIP dosyalarını okur.' },
    en: { soru: 'What can I delete from my Power BI report?', metin: 'Finds unused measures, columns and tables and says why they are unused. Gives you a cleaned copy as a separate file and compares it with the original.', not: 'Reads PBIX, PBIT and PBIP files.' },
  },
  {
    slug: 'sorgu-haritasi', gorsel: '/img/sorgu-haritasi/harita',
    tr: { soru: 'SQL sorgumdaki bu sayı nereden geliyor?', metin: 'Uzun bir sorguyu çalıştırmadan okur. Tabloların nasıl bağlandığını, her sütunun kökenini ve satır kaybettirebilecek kalıpları gösterir.', not: 'Veritabanına bağlanmaz; sorguyu yapıştırmak yeter.' },
    en: { soru: 'Where does this number in my SQL query come from?', metin: 'Reads a long query without running it. Shows how the tables join, where each column comes from and the patterns that can lose rows.', not: 'Does not connect to a database; just paste the query.' },
  },
  {
    slug: 'kiyas', gorsel: '/img/kiyas/ozet',
    tr: { soru: 'Excel raporumun toplamı neden değişti?', metin: 'Aynı raporun iki sürümünü satır satır eşleştirir. Farkın ne kadarının yeni, kalkan ve değişen satırlardan geldiğini tek cümleyle söyler. Aylık dosyalar birlikte verilirse birden sıçrayan kalemleri bulur.', not: 'Excel ve CSV. Satır sırası önemli değildir.' },
    en: { soru: 'Why did the total in my Excel report change?', metin: 'Matches two versions of the same report row by row and says in one sentence how much of the change comes from new, removed and changed rows. Given several months, it finds the items that suddenly jumped.', not: 'Excel and CSV. Row order does not matter.' },
  },
  {
    slug: 'sirdas-veri-maskeleme', gorsel: '/img/sirdas/tablo',
    tr: { soru: 'Bu tabloyu yapay zekâya nasıl sorarım?', metin: 'Seçilen ad, kod ve tutarları göndermeden önce gizler, gelen yanıtta yerine koyar.', not: 'Excel, Word, PowerPoint, PDF ve düz metin.' },
    en: { soru: 'How do I ask AI about this table?', metin: 'Hides the names, codes and amounts you pick before you send them, then puts them back in the answer.', not: 'Excel, Word, PowerPoint, PDF and plain text.' },
  },
  {
    slug: 'sentetik-veri-atolyesi', gorsel: '/img/sentetik-veri-atolyesi/iliskiler',
    tr: { soru: 'Gerçek veri olmadan neyle deneyeyim?', metin: 'Tabloları birbirini tutan örnek veri üretir. İstenirse yanında hatalı bir sürümü ve hataların cevap anahtarını da verir.', not: 'CSV, Excel, JSON ve SQL olarak iner.' },
    en: { soru: 'What can I test with when I have no real data?', metin: 'Generates sample data whose tables agree with each other. It can also give you a faulty version with an answer key to the errors.', not: 'Downloads as CSV, Excel, JSON and SQL.' },
  },
];

const SLUGLAR = new Set(CANTA.map((a) => a.slug));
export const cantada = (p: Project) => SLUGLAR.has(p.slug);
export const cantaProjesi = (a: CantaAraci) => PROJECTS.find((p) => p.slug === a.slug)!;
/** Kart listesi: çantadaki araçların ilkinin yerine tek kart ('canta'), ötekiler yok. */
export const kartlar = (liste: Project[]): (Project | 'canta')[] => {
  const ilk = liste.findIndex(cantada);
  return liste.flatMap((p, i) => (cantada(p) ? (i === ilk ? ['canta' as const] : []) : [p]));
};
