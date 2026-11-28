// Tanıtım videosu üreticisinin veri kaynağı: src/data/projects.ts'ten proje bilgisini JSON olarak verir.
// Kullanım: node araclar/tanitim/veri.mjs [--eksik] [slug ...]
//   --eksik : canlıda (url var), en az üç ekran görüntüsü olan ama video bloğu olmayan projeler
import { PROJECTS, CATEGORIES, ENV_LABEL, HOSTING_LABEL } from '../../src/data/projects.ts';

const args = process.argv.slice(2);
const eksik = args.includes('--eksik');
const slugs = args.filter((a) => !a.startsWith('--'));

const secilen = PROJECTS.filter((p) => {
  if (slugs.length) return slugs.includes(p.slug);
  if (eksik) return !p.video && p.url && (p.shots?.length ?? 0) >= 3;
  return false;
});

const cikti = secilen.map((p) => ({
  slug: p.slug,
  url: p.url,
  category: p.category,
  name: { tr: p.name, en: p.nameEn ?? p.name },
  categoryLabel: CATEGORIES[p.category],
  env: p.env ? ENV_LABEL[p.env] : null,
  hosting: HOSTING_LABEL[p.hosting],
  tagline: { tr: p.tr.tagline, en: p.en.tagline },
  problem: { tr: p.tr.problem, en: p.en.problem },
  solution: { tr: p.tr.solution ?? [], en: p.en.solution ?? [] },
  mcp: !!p.mcp,
  shots: p.shots.slice(0, 3).map((s) => ({ tr: s.src, en: s.srcEn ?? s.src, w: s.w, h: s.h, alt: s.alt })),
}));
process.stdout.write(JSON.stringify(cikti, null, 1));
