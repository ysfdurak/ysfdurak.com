// Ücretsiz formlar sayfası (/tr/formlar/, /en/worksheets/) için veri.
// Tek kaynak rehberlerin kendisidir: her rehberdeki <p class="form-indir"> paragrafı okunur, ayrı bir liste elle tutulmaz.
// Yeni bir rehbere form paragrafı eklendiğinde formlar sayfasına kendiliğinden girer.
import { existsSync } from 'node:fs';
import { REHBER_ESLEME, REHBER_KUMELERI } from './rehber';
import { GUIDE_GROUPS_EN } from './guides-en';

export interface Form {
  rehber: string; // rehberin adresi
  baslik: string; // rehberin başlığı
  konu: string; // kısa konu etiketi
  aciklama: string; // formun ne olduğu (paragraftaki metin)
  dosyalar: { ad: string; url: string }[];
  gorsel?: string; // varsa formun önizleme görseli
  kume: string;
}

type Md = { frontmatter: Record<string, string>; rawContent: () => string; file: string };

// Etiketler değişmeyene kadar silinir (iç içe ya da bölünmüş etiket kalmasın). Metin Astro'da kaçışlanarak yazılır.
const temizle = (h: string) => {
  let t = h, once;
  do { once = t; t = t.replace(/<[^>]*>/g, ''); } while (t !== once);
  return t.replace(/[<>]/g, '').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
};

function oku(dosyalar: Record<string, Md>, onek: string, kumeBul: (ad: string, fm: Record<string, string>) => [string, string]): Form[] {
  const sonuc: Form[] = [];
  for (const m of Object.values(dosyalar)) {
    const ad = m.file.split('/').pop()!.replace(/\.md$/, '');
    const p = m.rawContent().match(/<p class="form-indir">([\s\S]*?)<\/p>/);
    if (!p) continue;
    const ic = p[1];
    const dosya = [...ic.matchAll(/<a[^>]*href="(\/dosya\/[^"]+)"[^>]*>([^<]+)<\/a>/g)].map((x) => ({ url: x[1], ad: x[2].trim() }));
    if (!dosya.length) throw new Error(`${ad}: form paragrafında /dosya/ bağlantısı yok`);
    const aciklama = temizle(ic.replace(/<strong>[\s\S]*?<\/strong>/, '').replace(/<a[\s\S]*?<\/a>/g, ''));
    const kok = dosya[0].url.replace(/^\/dosya\//, '').replace(/\.\w+$/, '');
    const gorsel = existsSync(`public/img/rehber/formlar/${kok}.webp`) ? `/img/rehber/formlar/${kok}.webp` : undefined;
    const [kume, konu] = kumeBul(ad, m.frontmatter);
    sonuc.push({ rehber: `${onek}${ad}/`, baslik: m.frontmatter.title, konu, aciklama, dosyalar: dosya, gorsel, kume });
  }
  return sonuc.sort((a, b) => a.konu.localeCompare(b.konu, 'tr'));
}

/** Türkçe formlar, rehber kümelerine göre. */
export function formlarTr() {
  const md = import.meta.glob<Md>('../pages/tr/rehber/*.md', { eager: true });
  const hepsi = oku(md, '/tr/rehber/', (ad) => {
    const e = REHBER_ESLEME[ad];
    return [e.kume, e.etiket];
  });
  return REHBER_KUMELERI.map((k) => ({ id: k.id, baslik: k.baslik, formlar: hepsi.filter((f) => f.kume === k.id) })).filter((k) => k.formlar.length);
}

/** English worksheets, grouped like the English guides page. */
export function formlarEn() {
  const md = import.meta.glob<Md>('../pages/en/guides/*.md', { eager: true });
  const hepsi = oku(md, '/en/guides/', (_ad, fm) => [fm.group, fm.topic]);
  return GUIDE_GROUPS_EN.map((g) => ({ id: g.id, baslik: g.title, formlar: hepsi.filter((f) => f.kume === g.id) })).filter((g) => g.formlar.length);
}
