// Dört çözüm kümesi: numara, renk ve kısa açıklama. Ad ve adres parçası projects.ts → CATEGORIES'tedir.
// Sayılar (kaç canlı, kaç Rota kaydı) her derlemede verilerden hesaplanır; elle yazılmaz.
import { CATEGORIES, PROJECTS, type Category, type Lang } from './projects';
import { CANLI_PROJELER, YAYINDAKILER, kumeOf } from './rota';

export interface Kume {
  id: Category;
  no: string; // "01"
  /** CSS'te var(--k-<renk>) olarak kullanılır. */
  renk: 'teal' | 'blue' | 'purple' | 'amber' | 'rose';
  aciklama: { tr: string; en: string };
}

export const KUMELER: Kume[] = [
  {
    id: 'operasyon', no: '01', renk: 'teal',
    aciklama: {
      tr: 'Zaman etüdü, ergonomi, işgücü dengeleme, kaizen ve saha güvenliği',
      en: 'Time study, ergonomics, workforce balancing, kaizen and site safety',
    },
  },
  {
    id: 'veri', no: '02', renk: 'blue',
    aciklama: {
      tr: 'Bütçe kapanışı, Power BI model temizliği, vardiya raporları ve yapay zekâ için veri maskeleme',
      en: 'Budget close, Power BI model clean-up, shift reports and data masking for AI',
    },
  },
  {
    id: 'ekip', no: '03', renk: 'purple',
    aciklama: {
      tr: 'MCP destekli görev takibi, yönetici diyalog simülasyonu ve yetkinlik bazlı işe alım',
      en: 'MCP-enabled task tracking, manager dialogue practice and competency-based hiring',
    },
  },
  {
    id: 'ogrenme', no: '04', renk: 'amber',
    aciklama: {
      tr: 'Yaparak veri bilimi (SQL, Power BI, Python, Excel, istatistik) ve dil öğrenimi',
      en: 'Learning data skills by doing (SQL, Power BI, Python, Excel, statistics) and languages',
    },
  },
];

/** Yan projeler: Projeler sayfasının sonunda ayrı bölüm. KUMELER'e girmez; ana sayfa, Hakkımda ve alt bilgi dört ana kümeyi gösterir. */
export const YAN_KUME: Kume = {
  id: 'yan', no: '05', renk: 'rose',
  aciklama: { tr: 'İş dışı, kişisel projeler', en: 'Personal projects outside work' },
};

export const kumeAd = (id: Category, lang: Lang) => CATEGORIES[id][lang];
export const kumeSlug = (id: Category, lang: Lang) => (lang === 'tr' ? CATEGORIES[id].trSlug : CATEGORIES[id].enSlug);
export const kumeBul = (id: Category) => [...KUMELER, YAN_KUME].find((k) => k.id === id)!;

/** Kümedeki canlı (sitede sayfası olan) proje sayısı. */
export const canliSayisi = (id: Category) => CANLI_PROJELER.filter((p) => p.category === id).length;
/** Kümede Rota'da görünen ama henüz canlı olmayan kayıt sayısı (pilot, geliştiriliyor, beklemede, fikir). */
export const rotaSayisi = (id: Category) => YAYINDAKILER.filter((k) => k.durum !== 'canli' && kumeOf(k) === id).length;
