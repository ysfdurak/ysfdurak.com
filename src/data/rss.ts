// RSS akışı: sitedeki yenilikleri (Rota durum değişiklikleri + Rehber yazıları) okuyuculara bildirir.
// Adresler: /tr/rss.xml ve /en/rss.xml. Elle bakım gerekmez; rota.json ve Rehber dosyaları
// değiştikçe akış her derlemede kendiliğinden güncellenir.
// Rota kaydının guid'i id + tarih + durumdan oluşur: "durumları güncelle" bir kaydın tarihini ya da
// durumunu değiştirince okuyucu bunu YENİ bir haber olarak görür; değişmeyen kayıt tekrar düşmez.
import data from './rota.json';
import { DURUM_ETIKET, surumYaz, type RotaKaydi } from './rota';
import { PROJECTS, projectPath, type Lang } from './projects';
import { NAV } from '../i18n/ui';
import { SITE } from './site';

export interface Oge {
  title: string;
  link: string;
  guid: string;
  permalink: boolean;
  date: string; // YYYY-AA-GG
  /** Sayfada gösterilecek kısa ad (durum etiketi olmadan) ve durum. */
  name: string;
  durum?: string;
  /** Projenin şimdiki sürümü (surumler.mjs); guid'e girmez, yalnız sürüm değişince okuyucuya yeni haber düşmez. */
  surum?: string;
  description: string;
  category: string;
}

const xml = (s: string) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const mutlak = (u: string) => new URL(u, SITE.url).href;
// Rota notlarının kimi noktayla biter, kimi bitmez; nokta yalnız yoksa eklenir.
const cumle = (x: string) => (/[.!?…]$/.test(x.trim()) ? x.trim() : `${x.trim()}.`);
// Saat bilgisi yok; okuyucularda gün kaymasın diye öğlen (UTC) kabul edilir.
const rfc822 = (iso: string) => new Date(`${iso}T12:00:00Z`).toUTCString();

const METIN = {
  tr: {
    title: `${SITE.name} – Yenilikler`,
    description: 'Yeni projeler, durum değişiklikleri ve Rehber yazıları.',
    rota: 'Rota',
    rehber: 'Rehber',
  },
  en: {
    title: `${SITE.name} – Updates`,
    description: 'New projects and status changes from my roadmap.',
    rota: 'Roadmap',
    rehber: 'Guide',
  },
} as const;

function rotaOgeleri(lang: Lang): Oge[] {
  const bySlug = new Map(PROJECTS.map((p) => [p.slug, p]));
  return (data.projeler as RotaKaydi[])
    .filter((k) => k.yayinda)
    .map((k) => {
      const p = k.proje ? bySlug.get(k.proje) : undefined;
      const link = mutlak(p ? projectPath(p, lang) : k.canli_url ?? NAV[lang].rota);
      const not = k.durum_notu?.[lang];
      return {
        title: `${k.ad[lang]} · ${DURUM_ETIKET[k.durum][lang]}`,
        name: k.ad[lang],
        durum: k.durum,
        surum: surumYaz(k.id, lang),
        link,
        guid: `${SITE.url}/rota/${k.id}/${k.son_guncelleme}/${k.durum}`,
        permalink: false,
        date: k.son_guncelleme,
        description: not ? `${cumle(not)} ${k.aciklama[lang]}` : k.aciklama[lang],
        category: METIN[lang].rota,
      };
    });
}

function rehberOgeleri(): Oge[] {
  const dosyalar = import.meta.glob<{ frontmatter: Record<string, string>; url?: string; file: string }>(
    '../pages/tr/rehber/*.md',
    { eager: true },
  );
  return Object.values(dosyalar).map((m) => {
    const ad = m.file.split('/').pop()!.replace(/\.md$/, '');
    const link = mutlak(`/tr/rehber/${ad}/`);
    const fm = m.frontmatter;
    return {
      title: fm.title,
      name: fm.title,
      link,
      guid: link,
      permalink: true,
      date: fm.updated,
      description: fm.description,
      category: METIN.tr.rehber,
    };
  });
}

/** Akıştaki öğeler, en yeni önce. Yenilikler sayfası da aynı listeyi kullanır. */
export function yenilikler(lang: Lang): Oge[] {
  return [...rotaOgeleri(lang), ...(lang === 'tr' ? rehberOgeleri() : [])]
    .sort((a, b) => b.date.localeCompare(a.date) || a.title.localeCompare(b.title, lang))
    .slice(0, 60);
}

/** Yenilikler sayfasının yolu (RSS'i anlatır ve son değişiklikleri listeler). */
export const YENILIK_YOLU: Record<Lang, string> = { tr: '/tr/yenilikler/', en: '/en/updates/' };

export function rssXml(lang: Lang): string {
  const m = METIN[lang];
  const ogeler = yenilikler(lang);
  const self = mutlak(`/${lang}/rss.xml`);
  const son = ogeler[0]?.date ?? data.son_tarama;

  const items = ogeler
    .map(
      (o) => `    <item>
      <title>${xml(o.title)}</title>
      <link>${xml(o.link)}</link>
      <guid isPermaLink="${o.permalink}">${xml(o.guid)}</guid>
      <pubDate>${rfc822(o.date)}</pubDate>
      <category>${xml(o.category)}</category>
      <description>${xml(o.description)}</description>
    </item>`,
    )
    .join('\n');

  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>${xml(m.title)}</title>
    <link>${mutlak(NAV[lang].home)}</link>
    <description>${xml(m.description)}</description>
    <language>${lang === 'tr' ? 'tr-TR' : 'en-US'}</language>
    <lastBuildDate>${rfc822(son)}</lastBuildDate>
    <atom:link href="${self}" rel="self" type="application/rss+xml" />
${items}
  </channel>
</rss>
`;
}

export const rssYanit = (lang: Lang) =>
  new Response(rssXml(lang), { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
