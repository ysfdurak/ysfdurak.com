// Rota: projelerin güncel durumu. Veri src/data/rota.json dosyasındadır.
// "durumları güncelle" becerisi yalnızca o JSON dosyasını değiştirir.
// Derleme sırasında dosya kontrol edilir; hatalı kayıt varsa site yayınlanmaz.
import data from './rota.json';
import { PROJECTS, type Category, type Lang } from './projects';
import { SURUMLER } from './surumler.mjs'; // üretilir: projelerin kendi DURUM.md dosyasından (docs/SAYILAR.md)

export type Durum = 'canli' | 'pilot' | 'gelistiriliyor' | 'beklemede' | 'fikir';
export const DURUMLAR: Durum[] = ['canli', 'pilot', 'gelistiriliyor', 'beklemede', 'fikir'];

export const DURUM_ETIKET: Record<Durum, { tr: string; en: string }> = {
  canli: { tr: 'Canlı', en: 'Live' },
  pilot: { tr: 'Pilot / test', en: 'Pilot / testing' },
  gelistiriliyor: { tr: 'Geliştiriliyor', en: 'In development' },
  beklemede: { tr: 'Beklemede', en: 'On hold' },
  fikir: { tr: 'Fikir', en: 'Idea' },
};

type Metin = { tr: string; en: string };
export interface RotaKaydi {
  id: string;
  /** projects.ts'teki slug. Varsa ad, proje sayfasına bağlanır. */
  proje?: string;
  ad: Metin;
  aciklama: Metin;
  durum: Durum;
  /** Çözüm kümesi. Proje sayfası olan kayıtta projeden gelir; olmayan kayıtta zorunlu. */
  kume?: Category;
  /** false ise kayıt dosyada durur ama sayfada görünmez. */
  yayinda: boolean;
  canli_url?: string;
  repo?: string;
  son_guncelleme: string;
  durum_notu: Metin;
  /** Not yazılırken projenin sürümü. Sayfada görünmez; günlük denetim notun geride kalıp kalmadığına bundan bakar. */
  not_surumu?: string;
  /** Yalnız kişisel not; sayfada asla gösterilmez. */
  ozel_not?: string;
}

const tarih = /^\d{4}-\d{2}-\d{2}$/;
const slugs = new Set(PROJECTS.map((p) => p.slug));
const ids = new Set<string>();

for (const k of data.projeler as RotaKaydi[]) {
  const hata = (m: string) => { throw new Error(`rota.json → ${k.id ?? '?'}: ${m}`); };
  if (!k.id) hata('id boş');
  if (ids.has(k.id)) hata('id iki kez kullanılmış');
  ids.add(k.id);
  if (!DURUMLAR.includes(k.durum)) hata(`geçersiz durum "${k.durum}"`);
  if (typeof k.yayinda !== 'boolean') hata('yayinda true/false olmalı');
  if (!tarih.test(k.son_guncelleme)) hata('son_guncelleme YYYY-AA-GG olmalı');
  for (const alan of ['ad', 'aciklama'] as const) {
    if (!k[alan]?.tr || !k[alan]?.en) hata(`${alan} için TR ve EN dolu olmalı`);
  }
  for (const l of ['tr', 'en'] as const) {
    const v = k.durum_notu?.[l]?.match(/(?<![\d.])\d+\.\d+\.\d+(?![\d.])/);
    if (v) hata(`durum_notu.${l} içinde sürüm (${v[0]}) var: nottan sil, "not_surumu" alanına yaz; sayfadaki sürüm projeden kendiliğinden gelir`);
  }
  if (k.not_surumu !== undefined && !/^\d+\.\d+(\.\d+)?$/.test(k.not_surumu)) hata(`not_surumu "${k.not_surumu}" 1.2.3 biçiminde olmalı`);
  if (k.proje && !slugs.has(k.proje)) hata(`proje "${k.proje}" projects.ts içinde yok`);
  if (!k.proje && !k.kume) hata('proje sayfası olmayan kayıtta "kume" zorunlu (operasyon | veri | ekip | ogrenme | yan)');
  // Aynı proje Projeler'de bir kümede, Rota'da başka kümede görünmesin (Emanet: 16 Aralık 2026).
  const p = PROJECTS.find((x) => x.slug === k.proje);
  if (p && k.kume && k.kume !== p.category) hata(`kume "${k.kume}", projects.ts'te ${p.slug} "${p.category}": "kume" alanını sil, küme projeden gelir`);
  if (k.kume && !['operasyon', 'veri', 'ekip', 'ogrenme', 'yan'].includes(k.kume)) hata(`geçersiz kume "${k.kume}"`);
}
if (!tarih.test(data.son_tarama)) throw new Error('rota.json → son_tarama YYYY-AA-GG olmalı');

/** Sayfada yazan sürüm: "Sürüm 1.11.0" ya da "Tarayıcı 1.16.0 · Windows 2.11.0"; sürümü olmayan projede undefined. */
export function surumYaz(id: string, lang: Lang): string | undefined {
  const s = (SURUMLER as Record<string, { ad?: Metin; surum: string }[]>)[id];
  if (!s?.length) return undefined;
  return s.map((x) => `${x.ad ? x.ad[lang] : lang === 'tr' ? 'Sürüm' : 'Version'} ${x.surum}`).join(' · ');
}

export const SON_TARAMA: string = data.son_tarama;

/** Sayfada "Son güncelleme" olarak gösterilen tarih: son tarama ile görünür kayıtların en yenisinden büyük olanı.
 *  Böylece bir kaydın tarihi sayfa tarihinden yeni görünmez. */
export const SON_DEGISIKLIK: string = (data.projeler as RotaKaydi[])
  .filter((k) => k.yayinda)
  .reduce((m, k) => (k.son_guncelleme > m ? k.son_guncelleme : m), data.son_tarama);

/** Sayfada gösterilecek kayıtlar, durum grubuna göre; grup içinde en yeni güncelleme önce. */
export function rotaGruplari() {
  const gorunur = (data.projeler as RotaKaydi[]).filter((k) => k.yayinda);
  return DURUMLAR.map((d) => ({
    durum: d,
    kayitlar: gorunur
      .filter((k) => k.durum === d)
      .sort((a, b) => b.son_guncelleme.localeCompare(a.son_guncelleme) || a.ad.tr.localeCompare(b.ad.tr, 'tr')),
  })).filter((g) => g.kayitlar.length > 0);
}

export function tarihYaz(iso: string, lang: Lang) {
  const [y, m, d] = iso.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString(lang === 'tr' ? 'tr-TR' : 'en-GB', {
    day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC',
  });
}

/** Kaydın çözüm kümesi: proje sayfası varsa projenin kategorisi, yoksa kaydın kendi alanı. */
export function kumeOf(k: RotaKaydi): Category {
  return PROJECTS.find((p) => p.slug === k.proje)?.category ?? k.kume!;
}

/** Sayfada görünen kayıtlar. */
export const YAYINDAKILER: RotaKaydi[] = (data.projeler as RotaKaydi[]).filter((k) => k.yayinda);

/** Canlı sayılan proje sayfaları: Rota kaydı "canli" olanlar (kaydı olmayan proje sayfası canlı sayılır).
 *  Ana sayfa ve küme sayıları bunu kullanır; böylece "canlı" sayısı Rota'daki Canlı sayısıyla aynı kalır
 *  ve pilottaki bir projenin (ör. Emanet) sayfası hem canlı hem "yolda" diye iki kez sayılmaz. */
export const CANLI_PROJELER = PROJECTS.filter((p) => {
  const k = YAYINDAKILER.find((r) => r.proje === p.slug);
  return !k || k.durum === 'canli';
});

// Koruma (hata defteri, 14 Aralık 2026): ana sayfadaki "canlı proje" sayısı Rota'daki Canlı sayısına eşit olmalı.
// Eşit değilse ya canlı bir Rota kaydının "proje" bağı eksiktir ya da Rota'da kaydı olmayan bir proje sayfası vardır.
{
  const canliRota = YAYINDAKILER.filter((k) => k.durum === 'canli').length;
  if (CANLI_PROJELER.length !== canliRota) {
    throw new Error(`rota.ts → canlı sayısı tutarsız: ana sayfa ${CANLI_PROJELER.length}, Rota ${canliRota}. Canlı Rota kayıtlarının "proje" alanını ve Rota'da kaydı olmayan proje sayfalarını kontrol et.`);
  }
}
