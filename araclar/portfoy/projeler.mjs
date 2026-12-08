// src/data/projects.ts kayıtlarını JSON olarak yazar (Node 22.6+ tür ayıklamasıyla): portföy denetimleri okur.
// Kullanım: node --experimental-strip-types --no-warnings araclar/portfoy/projeler.mjs > projeler.json
const m = await import(new URL('../../src/data/projects.ts', import.meta.url));
const P = Object.values(m).find((v) => Array.isArray(v) && v[0]?.slug);
console.log(JSON.stringify(P.map((p) => ({
  slug: p.slug, name: p.name, hosting: p.hosting, env: p.env, url: p.url,
  repos: [p.repo, ...(p.repos || []).map((r) => r.url)].filter(Boolean).map((u) => u.replace(/\/$/, '').split('/').pop()),
  en: !!(p.langParam || p.urlEn), trOnly: !!p.turkishOnly, download: !!p.download, mcp: !!p.mcp, kurulum: !!p.kurulum,
  video: p.video ? { src: p.video.src, srcEn: p.video.srcEn || null } : null,
})), null, 1));
