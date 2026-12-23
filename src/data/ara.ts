// Site içi arama dizini: /tr/ara.json ve /en/ara.json (Base.astro'daki arama penceresi indirir).
// Alanlar: g grup (proje | rehber | sayfa), t başlık, u adres, o alt satır (küme · kısa açıklama),
// d durum anahtarı (rozet rengi için), e rozet yazısı. Elle bakım yok; projeler, Rota ve Rehber'den üretilir.
// Sıra: pencere boşken bu sıra gösterilir (kümelere göre, her kümede önce canlılar, sonra Rota aşamaları).
import { PROJECTS, CATEGORIES, projectName, projectPath, type Lang } from './projects';
import { YAYINDAKILER, DURUMLAR, DURUM_ETIKET, kumeOf } from './rota';
import { KUMELER } from './kumeler';
import { REHBER_KUMELERI, rehberYazilari } from './rehber';
import { guidesEn } from './guides-en';
import { NAV } from '../i18n/ui';
import { CANTA_AD, CANTA_YOL } from './canta';

export interface AraKaydi { g: 'proje' | 'rehber' | 'sayfa'; t: string; u: string; o: string; d: string; e: string }

const kisa = (m: string, n = 110) => (m.length <= n ? m : m.slice(0, n - 1).replace(/\s+\S*$/, '') + '…');

export function araDizini(lang: Lang): AraKaydi[] {
  const tr = lang === 'tr';
  const kayit: AraKaydi[] = [];
  const etiket = (d: string) => (d === 'canli' ? (tr ? 'Canlı' : 'Live') : d === 'pilot' ? 'Pilot' : DURUM_ETIKET[d as keyof typeof DURUM_ETIKET][lang]);
  const sayfasiOlanlar = new Set(PROJECTS.map((p) => p.slug));

  for (const k of KUMELER) {
    const kume = CATEGORIES[k.id][lang];
    const satirlar: (AraKaydi & { sira: number })[] = [];
    for (const p of PROJECTS.filter((x) => x.category === k.id)) {
      const r = YAYINDAKILER.find((x) => x.proje === p.slug);
      const d = r?.durum ?? 'canli';
      satirlar.push({ g: 'proje', t: projectName(p, lang), u: projectPath(p, lang), o: `${kume} · ${kisa(p[lang].tagline)}`, d, e: etiket(d), sira: DURUMLAR.indexOf(d) });
    }
    for (const r of YAYINDAKILER.filter((x) => kumeOf(x) === k.id && !(x.proje && sayfasiOlanlar.has(x.proje)))) {
      satirlar.push({ g: 'proje', t: r.ad[lang], u: `${NAV[lang].rota}#${r.id}`, o: `${kume} · ${kisa(r.aciklama[lang])}`, d: r.durum, e: etiket(r.durum), sira: DURUMLAR.indexOf(r.durum) });
    }
    satirlar.sort((a, b) => a.sira - b.sira).forEach(({ sira, ...x }) => kayit.push(x));
  }

  if (tr) {
    const yazilar = rehberYazilari();
    for (const rk of REHBER_KUMELERI) {
      for (const y of yazilar.filter((x) => x.kume === rk.id)) {
        kayit.push({ g: 'rehber', t: y.title, u: y.url, o: `${y.etiket} · ${kisa(y.description)}`, d: 'rehber', e: `${y.dakika} dk` });
      }
    }
  } else {
    for (const y of guidesEn()) kayit.push({ g: 'rehber', t: y.title, u: y.url, o: `${y.topic} · ${kisa(y.description)}`, d: 'rehber', e: `${y.minutes} min` });
  }

  const sayfalar = tr
    ? [[CANTA_AD.tr, CANTA_YOL.tr, 'Excel, Power BI ve SQL raporları için beş araç'], ['Hakkımda', NAV.tr.about, 'Kim olduğum ve nasıl çalıştığım'], ['İletişim', NAV.tr.contact, 'Kurum içi kurulum, geri bildirim, iş birliği'], ['Rota', NAV.tr.rota, 'Bütün projelerin güncel durumu'], ['Yenilikler', '/tr/yenilikler/', 'Son değişiklikler ve RSS'], ['Gizlilik politikası', '/tr/gizlilik/', 'Hangi veri, nerede, ne kadar süre']]
    : [[CANTA_AD.en, CANTA_YOL.en, 'Five tools for Excel, Power BI and SQL reports'], ['About', NAV.en.about, 'Who I am and how I work'], ['Contact', NAV.en.contact, 'In-company setup, feedback, collaboration'], ['Roadmap', NAV.en.rota, 'Where every project stands'], ['Updates', '/en/updates/', 'Recent changes and RSS'], ['Privacy policy', '/en/privacy/', 'Which data, where, for how long']];
  for (const [t, u, o] of sayfalar) kayit.push({ g: 'sayfa', t, u, o, d: '', e: '' });
  return kayit;
}

export const araYanit = (lang: Lang) =>
  new Response(JSON.stringify(araDizini(lang)), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
