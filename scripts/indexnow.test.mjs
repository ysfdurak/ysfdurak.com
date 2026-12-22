import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { ANAHTAR, SITE, adresler, calistir, karsilastir, ozet } from './indexnow.mjs';
import { denetle, haritaDenetle } from './arama-kontrolu.mjs';

const sayfa = (t, m, ek = '') => `<head><title>${t}</title><meta name="description" content="a">${ek}</head><main><script>x=${Math.random()}</script><p>${m}</p></main>`;

test('Anahtar dosyası sitede, içeriği anahtarın kendisi', () => {
  assert.match(ANAHTAR, /^[a-zA-Z0-9-]{8,128}$/);
  assert.equal(readFileSync(new URL(`../public/${ANAHTAR}.txt`, import.meta.url), 'utf8'), ANAHTAR);
});

test('Özet yalnız görünen metne bakar; stil dosyası adı ve betik değişince aynı kalır', () => {
  assert.equal(ozet(sayfa('A', 'bir')), ozet(sayfa('A', 'bir', '<link href="/_astro/ui.x9.css">')));
  assert.notEqual(ozet(sayfa('A', 'bir')), ozet(sayfa('A', 'iki')));
  assert.notEqual(ozet(sayfa('A', 'bir')), ozet(sayfa('B', 'bir')));
  assert.equal(ozet('<title>Just a moment...</title>'), null);
});

test('Değişen, yeni ve kalkan bildirilir; okunamayan bildirilmez ve özeti korunur', () => {
  const s = karsilastir({ a: '1', b: '1', c: '1', e: '1' }, { a: '1', b: '2', d: '1', e: null });
  assert.deepEqual(s.bildir, ['b', 'd', 'c']);
  assert.deepEqual(s.yeni, { a: '1', b: '2', d: '1', e: '1' });
});

test('Yalnız kendi alan adımızın adresleri (alt alan adları ayrı anahtar ister)', () => {
  assert.deepEqual(adresler(`<loc>${SITE}/tr/</loc><loc>https://pusula.ysfdurak.com/</loc>`), [`${SITE}/tr/`]);
});

function sahte({ gonderim = 200, bozuk = 0 } = {}) {
  const istek = [];
  const getir = async (u, o = {}) => {
    if (o.method === 'POST') { istek.push(JSON.parse(o.body)); return new Response('', { status: gonderim }); }
    if (u.endsWith('.txt')) return new Response(ANAHTAR);
    if (u.endsWith('sitemap-0.xml')) return new Response([1, 2, 3].map((n) => `<loc>${SITE}/${n}/</loc>`).join(''));
    if (Number(u.split('/').at(-2)) <= bozuk) return new Response('', { status: 503 });
    return new Response(sayfa(u, u));
  };
  return { getir, istek };
}

test('Uçtan uca: ilk yayında hepsi gider, değişiklik yoksa istek atılmaz', async () => {
  const s = sahte();
  const ilk = await calistir({ once: {}, getir: s.getir, log() {} });
  assert.equal(s.istek[0].urlList.length, 3);
  assert.equal(s.istek[0].host, 'ysfdurak.com');
  await calistir({ once: ilk.yeni, getir: s.getir, log() {} });
  assert.equal(s.istek.length, 1);
});

test('Reddedilen gönderim ve okunamayan site hata verir (özet dosyası yazılmaz)', async () => {
  await assert.rejects(calistir({ once: {}, getir: sahte({ gonderim: 403 }).getir, log() {} }), /403/);
  await assert.rejects(calistir({ once: {}, getir: sahte({ bozuk: 1 }).getir, log() {} }), /okunamadı/);
});

test('Arama denetimi kısa, uzun ve tekrarlı alanı; site haritası uydurma tarihi yakalar', () => {
  const iyi = { yol: '/a/', baslik: 'x'.repeat(40), aciklama: 'y'.repeat(130) };
  assert.equal(denetle([iyi]).length, 0);
  assert.equal(denetle([{ ...iyi, baslik: 'Kıyas | Yusuf Durak' }]).length, 1);
  assert.equal(denetle([{ ...iyi, baslik: 'x'.repeat(66) }]).length, 1);
  assert.equal(denetle([{ ...iyi, aciklama: 'kısa' }]).length, 1);
  assert.equal(denetle([iyi, { ...iyi, yol: '/b/' }]).length, 2);
  const url = (yol, t) => `<url><loc>${SITE}${yol}</loc>${t ? `<lastmod>${t}</lastmod>` : ''}</url>`;
  const tarih = new Map([['/tr/rehber/x/', '2026-12-18']]);
  assert.equal(haritaDenetle(url('/tr/rehber/x/', '2026-12-18T00:00:00.000Z') + url('/tr/'), tarih).length, 0);
  assert.equal(haritaDenetle(url('/tr/', '2026-12-21T20:28:11.356Z'), tarih).length, 1);
});

test('Bildirim işi yalnız workflow_dispatch ile koşar (check_run olayında önbellek yazılamıyor)', () => {
  const yml = readFileSync(new URL('../.github/workflows/indexnow.yml', import.meta.url), 'utf8');
  const bildir = yml.slice(yml.indexOf('\n  bildir:'));
  assert.match(bildir, /if: github\.event_name == 'workflow_dispatch'\n/);
  assert.match(bildir, /actions\/cache\/save/);
  assert.match(yml, /gh workflow run indexnow\.yml --ref/);
});
