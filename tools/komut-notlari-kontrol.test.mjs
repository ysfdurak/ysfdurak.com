// komut-notlari-kontrol.mjs testi: node --test tools/komut-notlari-kontrol.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { denetle } from './komut-notlari-kontrol.mjs';

const md = (satir) => `# Notlar\n\n## Sağlık adresleri\n\n| Proje | Komut | Beklenen | Kaynak |\n|---|---|---|---|\n${satir}\n\n## Başka\n`;
const ts = `  {\n    slug: 'pusula',\n    url: 'https://pusula.ysfdurak.com/',\n    health: '/healthz',\n  },\n`;
const kod = { 'pusula-is-takip:server/app.js': "if (path === '/healthz') return json(res, 200, { ok: true });" };
const okuyucu = async (depo, dosya) => kod[`${depo}:${dosya}`] ?? null;
const satir = yol => `| Pusula | \`curl -s https://pusula.ysfdurak.com${yol}\` | 200 | \`pusula-is-takip/server/app.js\` |`;

test('doğru adres temiz', async () => {
  assert.deepEqual(await denetle(md(satir('/healthz')), ts, okuyucu), []);
});

test('hata defteri: /saglik yazılırsa kodda olmadığı ve projects.ts ile çeliştiği yakalanır', async () => {
  const h = await denetle(md(satir('/saglik')), ts, okuyucu);
  assert.ok(h.some(x => /\/saglik adresi .* içinde yok/.test(x)), h.join('\n'));
  assert.ok(h.some(x => /tabloda \/saglik, projects\.ts'te \/healthz/.test(x)), h.join('\n'));
});

test('health alanı olan proje tabloda yoksa yakalanır', async () => {
  const h = await denetle(md('| Başka | `curl -s https://baska.ysfdurak.com/healthz` | 200 | `pusula-is-takip/server/app.js` |'), ts, okuyucu);
  assert.ok(h.some(x => /pusula\.ysfdurak\.com: .*tabloda satır yok/.test(x)), h.join('\n'));
});

test('okunamayan kaynak bulgu', async () => {
  const h = await denetle(md(satir('/healthz').replace('server/app.js', 'server/yok.js')), ts, okuyucu);
  assert.ok(h.some(x => /okunamadı/.test(x)));
});
