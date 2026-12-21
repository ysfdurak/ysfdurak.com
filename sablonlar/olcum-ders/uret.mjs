// Kesit ders okuma sayfalarına ortak ölçümü ekler (21 Aralık 2026).
// Kullanım: node uret.mjs <uygulama kökü> <proje adı>   örn. node uret.mjs ../kesit-sql kesit-sql
//  1) olcum-ders.js'yi uygulama köküne yazar.
//  2) <kök>/ders/**/index.html sayfalarında güvenlik politikasına olcum.ysfdurak.com'u ekler ve
//     tasima.js etiketinin hemen ardına olcum-ders.js etiketini koyar. Zaten eklenmişse dokunmaz (tekrar çalıştırılabilir).
// Ders sayfası üreticileri de aynı dönüşümü kendisi yapar; bu betik üretilmiş sayfaları yeniden üretmeden günceller.
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

export const OLCUM = 'https://olcum.ysfdurak.com';
// Alt bilgiye gizlilik bağlantısı: ne ölçüldüğü ve nasıl kapatılacağı ysfdurak.com/tr/gizlilik/ sayfasında.
export const ALT = '<a href="/">Kesit ana sayfası</a></footer>';
export const ALT_YENI = '<a href="/">Kesit ana sayfası</a> · <a href="https://ysfdurak.com/tr/gizlilik/">Anonim kullanım ölçümü</a></footer>';
export function donustur(html, proje) {
  if (html.includes('olcum-ders.js')) return html;
  const t = /<script src="((?:\.\.\/)+)tasima\.js"><\/script>/.exec(html);
  if (!t) throw new Error('tasima.js etiketi yok');
  let h = html.replace(/(<meta http-equiv="Content-Security-Policy" content="[^"]*?script-src 'self')([^"]*")/, `$1 ${OLCUM}$2`);
  h = h.replace(/(<meta http-equiv="Content-Security-Policy" content="[^"]*?)(; base-uri)/, `$1; connect-src ${OLCUM}$2`);
  if (h === html || !h.includes(`connect-src ${OLCUM}`)) throw new Error('güvenlik politikası beklenen biçimde değil');
  h = h.replace(t[0], `${t[0]}<script src="${t[1]}olcum-ders.js" data-proje="${proje}" defer></script>`);
  return h.replace(ALT, ALT_YENI);
}
function sayfalar(d) {
  return readdirSync(d).flatMap((a) => { const y = join(d, a); return statSync(y).isDirectory() ? sayfalar(y) : a.endsWith('.html') ? [y] : []; });
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [kok, proje] = process.argv.slice(2);
  if (!kok || !/^kesit-[a-z]+$/.test(proje || '')) { console.error('Kullanım: node uret.mjs <uygulama kökü> <kesit-proje>'); process.exit(2); }
  writeFileSync(join(kok, 'olcum-ders.js'), readFileSync(join(dirname(fileURLToPath(import.meta.url)), 'olcum-ders.js'), 'utf8'));
  const d = join(kok, 'ders');
  let n = 0;
  if (existsSync(d)) for (const f of sayfalar(d)) { const e = readFileSync(f, 'utf8'), y = donustur(e, proje); if (y !== e) { writeFileSync(f, y); n++; } }
  console.log(`${kok}: olcum-ders.js yazıldı, ${n} sayfa güncellendi`);
}
