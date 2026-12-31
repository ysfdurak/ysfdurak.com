// Hangi uygulamada kullanım ölçümü var? Tek kaynak sunucu/olcum/kapsam.json (araclar/guvenlik/tara.py depolarla karşılaştırır).
// Gizlilik politikasındaki iki liste buradan üretilir; kapsam.json'a eklenen uygulamanın adı burada yoksa derleme durur.
import kapsam from '../../sunucu/olcum/kapsam.json';
import type { Lang } from './projects';

/** Depo → sitede görünen ad. null: ziyaretçiye ayrı uygulama olarak sunulmayan depo (Kesit tek adla yazılır, WDL yayında değil). */
const AD: Record<string, { tr: string; en: string } | null> = {
  'aday_atolyesi': { tr: 'Aday Atölyesi', en: 'Aday Atölyesi' },
  'ariza-defteri': { tr: 'Arıza Defteri', en: 'Arıza Defteri' },
  'butce-sapmasi-rapor-otomasyonu': { tr: 'Bütçe Sapması (tarayıcı)', en: 'Budget Variance (browser)' },
  'destek-merkezi': { tr: 'Destek Merkezi', en: 'Destek Merkezi' },
  'diyalog-atolyesi': { tr: 'Diyalog Atölyesi', en: 'Diyalog Atölyesi' },
  'emanet': { tr: 'Emanet + Usta', en: 'Emanet + Usta' },
  'ingilizce-ogrenme-atolyesi': { tr: 'İngilizce Atölyesi', en: 'İngilizce Atölyesi' },
  'ivme-oneri-kaizen': { tr: 'İvme', en: 'İvme' },
  'kalkan': { tr: 'Kalkan', en: 'Kalkan' },
  'kivilcim-zihin-oyunlari': { tr: 'Kıvılcım', en: 'Kıvılcım' },
  'nabiz': { tr: 'Nabız', en: 'Nabız' },
  'pusula-is-takip': { tr: 'Pusula', en: 'Pusula' },
  'termin-olasiligi': { tr: 'Termin Olasılığı', en: 'Deadline Odds (Termin Olasılığı)' },
  'video-zaman-etudu': { tr: 'Video İş Etüdü (tarayıcı)', en: 'Video Work Study (browser)' },
  'zimmet': { tr: 'Zimmet', en: 'Zimmet' },
  'ShiftFlow': { tr: 'ShiftFlow', en: 'ShiftFlow' },
  'durus-ergonomi': { tr: 'Duruş', en: 'Duruş' },
  // Kesit uygulamaları 21 Aralık 2026'da ölçüme geçti (önce SQL, aynı gün diğerleri ve ana sayfa); her biri kendi adıyla listede.
  'kesit-sql': { tr: 'Kesit SQL', en: 'Kesit SQL' },
  'kesit-powerbi': { tr: 'Kesit Power BI', en: 'Kesit Power BI' },
  'kesit-python': { tr: 'Kesit Python', en: 'Kesit Python' },
  'kesit-istatistik': { tr: 'Kesit İstatistik', en: 'Kesit Statistics' },
  'kesit-excel': { tr: 'Kesit Excel', en: 'Kesit Excel' },
  'ysfdurak.github.io': { tr: 'Kesit ana sayfası', en: 'Kesit home page' },
  'kiyas': { tr: 'Kıyas', en: 'Kıyas' },
  'measure-sieve': { tr: 'Measure Sieve', en: 'Measure Sieve' },
  'sentetik-veri-atolyesi': { tr: 'Sentetik Veri Atölyesi', en: 'Synthetic Data Workshop' },
  'sirdas': { tr: 'Sırdaş', en: 'Sırdaş' },
  'otopano': null, // yayına alınınca adı yazılır (22 Aralık 2026: henüz canlı adresi yok)
  'sorgu-haritasi': { tr: 'Sorgu Haritası', en: 'Query Map' },
  'tesvik-laboratuvari': { tr: 'Teşvik Laboratuvarı', en: 'Incentive Lab' },
  'warehouse-decision-lab': null,
  'sorter-studio': null,
};

const adlar = (depolar: Record<string, string>, lang: Lang) => {
  const l = Object.keys(depolar).flatMap((d) => {
    if (!(d in AD)) throw new Error(`olcum.ts → kapsam.json'daki "${d}" için görünen ad yok: AD'ye ekle (gizlilik politikası bu listeden üretilir)`);
    const ad = AD[d];
    return ad ? [ad[lang]] : [];
  }).sort((a, b) => a.localeCompare(b, lang === 'tr' ? 'tr' : 'en'));
  return new Intl.ListFormat(lang === 'tr' ? 'tr-TR' : 'en-GB', { type: 'conjunction' }).format(l);
};
export const olcumListeleri = (lang: Lang) => ({ acik: adlar(kapsam.olculen, lang), kapali: adlar(kapsam.soz, lang) });
