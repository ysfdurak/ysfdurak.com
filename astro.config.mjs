// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { PROJECTS } from './src/data/projects.ts';
import { kesitHaritasi } from './scripts/kesit-haritasi.mjs';
import { cspBasliklari } from './scripts/csp-basliklari.mjs';
import { rehberTarihleri } from './scripts/rehber-tarihleri.mjs';

// Tek site haritası: Search Console'a yalnızca https://ysfdurak.com/sitemap-index.xml verilir.
// - Sitenin kendi sayfaları (sitemap-0.xml)
// - Alt alan adlarında çalışan uygulamaların giriş adresleri (projects.ts'teki url alanından otomatik)
// - Kendi site haritası olan uygulamalar (aşağıdaki liste) dizine ek harita olarak bağlanır
// - Kesit uygulamaları (kesit.ysfdurak.com): sitemap-kesit.xml, çapraz gönderim (iki site aynı Search Console
//   hesabında doğrulanmış). github.io'nun kendi haritaları "Getirilemedi"de kaldığı için (Aralık 2026).
//   Üretim: scripts/kesit-haritasi.mjs
const KENDI_HARITASI = [
  'https://ingilizce-atolyesi.ysfdurak.com/sitemap.xml',
  'https://durus.ysfdurak.com/sitemap.xml',
  'https://sirdas.ysfdurak.com/sitemap.xml',
  'https://ysfdurak.com/sitemap-kesit.xml',
];
const uygulamaAdresleri = PROJECTS.map((p) => p.url)
  .filter((u) => u && /^https:\/\/[a-z0-9-]+\.ysfdurak\.com\//.test(u))
  .filter((u) => !KENDI_HARITASI.some((h) => h.startsWith(new URL(u).origin)));

// Site haritasındaki <lastmod> yalnız gerçek içerik tarihi bilinen sayfaya (rehberler, ön bilgideki updated) yazılır.
// Aralık 2026'ya kadar her derlemede bütün adreslere derleme anı yazılıyordu: arama motoru yanlış tarihi güvenilmez sayar.
const rehberTarihi = rehberTarihleri();

// Site tamamen statik üretilir (dist/). Cloudflare Workers bu klasörü yayınlar.
export default defineConfig({
  site: 'https://ysfdurak.com',
  trailingSlash: 'always',
  // Satır içi betikler için özet (hash): her sayfanın <head>'ine, o sayfadaki betiklerin özetini taşıyan bir CSP meta etiketi eklenir.
  // _headers'taki CSP ile birlikte uygulanır; _headers'a derleme sonunda bütün sayfaların özetleri yazılır (csp-basliklari.mjs).
  security: {
    csp: {
      // Base.astro'daki iki is:inline betiğin özetleri (Astro is:inline betikleri kendisi özetlemez).
      // Betiklerden birinin tek karakteri değişirse özet değişir: scripts/csp-kontrolu.mjs derlemeden sonra bunu yakalar.
      scriptDirective: {
        resources: ["'self'", 'https://olcum.ysfdurak.com'],
        hashes: ['sha256-b3UZrsxZAH/2qxwld2Uc2Rhx6iorywZCtdGlHqOZPm4=', // Rapor Çantası: son açılan araç üstte (CantaPage.astro)
          'sha256-aj2/ph3TINtbU/+6sfMVGOFwJ1kvBd94X/cmEcFVpFM=', 'sha256-1ykPkMkrfpRfP+Zc6Z/XQfjYbqPuEyF95fwS7bHhA+E='],
      },
      styleDirective: { resources: ["'self'", "'unsafe-inline'"] },
    },
  },
  i18n: {
    locales: ['tr', 'en'],
    defaultLocale: 'tr',
    routing: { prefixDefaultLocale: true, redirectToDefaultLocale: false },
  },
  integrations: [
    kesitHaritasi(),
    cspBasliklari(),   // dist/_headers: script-src'ye sayfa özetlerinin birleşimi (scripts/csp-basliklari.mjs)
    sitemap({
      i18n: { defaultLocale: 'tr', locales: { tr: 'tr-TR', en: 'en-US' } },
      filter: (page) => page !== 'https://ysfdurak.com/',
      customPages: uygulamaAdresleri,
      customSitemaps: KENDI_HARITASI,
      serialize: (oge) => {
        const tarih = rehberTarihi.get(new URL(oge.url).pathname);
        return tarih && oge.url.startsWith('https://ysfdurak.com/') ? { ...oge, lastmod: tarih } : oge;
      },
    }),
  ],
});
