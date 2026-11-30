// Site içi arama dizini: /tr/ara.json ve /en/ara.json (Base.astro'daki arama penceresi indirir).
// t: başlık, u: adres, o: kısa özet, k: tür etiketi. Elle bakım yok; projeler, Rota ve Rehber'den üretilir.
import { PROJECTS, CATEGORIES, projectName, projectPath, type Lang } from './projects';
import { YAYINDAKILER, DURUM_ETIKET } from './rota';
import { rehberYazilari } from './rehber';
import { NAV } from '../i18n/ui';

export function araDizini(lang: Lang) {
  const tr = lang === 'tr';
  const kayit: { t: string; u: string; o: string; k: string }[] = [];
  for (const p of PROJECTS) {
    kayit.push({ t: projectName(p, lang), u: projectPath(p, lang), o: `${p[lang].tagline} ${CATEGORIES[p.category][lang]}`, k: tr ? 'Proje' : 'Project' });
  }
  const sayfasiOlanlar = new Set(PROJECTS.map((p) => p.slug));
  for (const k of YAYINDAKILER) {
    if (k.proje && sayfasiOlanlar.has(k.proje)) continue;
    kayit.push({ t: k.ad[lang], u: `${NAV[lang].rota}#${k.id}`, o: k.aciklama[lang], k: `Rota · ${DURUM_ETIKET[k.durum][lang]}` });
  }
  if (tr) {
    for (const g of rehberYazilari()) kayit.push({ t: g.title, u: g.url, o: `${g.etiket} · ${g.description}`, k: 'Rehber' });
  }
  const sayfalar = tr
    ? [['Hakkımda', NAV.tr.about, 'Kim olduğum ve nasıl çalıştığım'], ['İletişim', NAV.tr.contact, 'Kurum içi kurulum, geri bildirim, iş birliği'], ['Gizlilik politikası', '/tr/gizlilik/', 'Hangi veri, nerede, ne kadar süre'], ['Yenilikler', '/tr/yenilikler/', 'Son değişiklikler ve RSS']]
    : [['About', NAV.en.about, 'Who I am and how I work'], ['Contact', NAV.en.contact, 'In-company setup, feedback, collaboration'], ['Privacy policy', '/en/privacy/', 'Which data, where, for how long'], ['Updates', '/en/updates/', 'Recent changes and RSS']];
  for (const [t, u, o] of sayfalar) kayit.push({ t, u, o, k: tr ? 'Sayfa' : 'Page' });
  return kayit;
}

export const araYanit = (lang: Lang) =>
  new Response(JSON.stringify(araDizini(lang)), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
