// Derlenmiş sitede (dist/) her satır içi betiğin özeti, o sayfanın CSP meta etiketinde var mı?
// Yoksa tarayıcı betiği engeller (gece modu, ölçüm). Kullanım: npm run build && node scripts/csp-kontrolu.mjs
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const dosyalar = [];
(function gez(d) { for (const a of readdirSync(d)) { const y = join(d, a); statSync(y).isDirectory() ? gez(y) : y.endsWith('.html') && dosyalar.push(y); } })('dist');

let eksik = 0;
for (const f of dosyalar) {
  const s = readFileSync(f, 'utf8');
  const meta = s.match(/<meta http-equiv="content-security-policy" content="([^"]*)"/i);
  if (!meta) { console.error(`CSP meta etiketi yok: ${f}`); eksik++; continue; }
  for (const m of s.matchAll(/<script(?![^>]*\bsrc=)([^>]*)>([\s\S]*?)<\/script>/g)) {
    if (/type="application\/(ld\+)?json"/.test(m[1])) continue;
    const ozet = `'sha256-${createHash('sha256').update(m[2]).digest('base64')}'`;
    if (!meta[1].includes(ozet)) { console.error(`${f}: özeti CSP'de olmayan betik ${ozet}: ${m[2].trim().slice(0, 60)}`); eksik++; }
  }
}
// Başlık (dist/_headers) da her özeti içermeli ve 'unsafe-inline' taşımamalı: iki CSP birlikte uygulanır (kesişim)
const baslik = readFileSync('dist/_headers', 'utf8').match(/Content-Security-Policy:[^\n]*script-src ([^;\n]*)/);
if (!baslik) { console.error('dist/_headers: CSP script-src yok'); eksik++; }
else {
  if (baslik[1].includes("'unsafe-inline'")) { console.error("dist/_headers: script-src 'unsafe-inline' içeriyor"); eksik++; }
  for (const f of dosyalar) {
    const meta = readFileSync(f, 'utf8').match(/<meta http-equiv="content-security-policy" content="([^"]*)"/i);
    for (const h of (meta ? meta[1] : '').match(/'sha256-[A-Za-z0-9+/=]+'/g) || [])
      if (!baslik[1].includes(h)) { console.error(`dist/_headers: ${h} yok (${f})`); eksik++; break; }
  }
}
if (eksik) { console.error(`\n${eksik} sorun. astro.config.mjs → security.csp.scriptDirective.hashes'i güncelle.`); process.exit(1); }
console.log(`${dosyalar.length} sayfa: bütün satır içi betiklerin özeti CSP'de.`);
