// Kesit çapraz site haritası: ayıklama, yazım ve derleme çıktısı (dist varsa).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { adresleriAyikla, haritaYaz } from './kesit-haritasi.mjs';

test('yalnız github.io adresleri ayıklanır', () => {
  const xml = '<urlset><url><loc> https://ysfdurak.github.io/kesit-sql/ </loc></url><url><loc>https://ornek.com/x</loc></url></urlset>';
  assert.deepEqual(adresleriAyikla(xml), ['https://ysfdurak.github.io/kesit-sql/']);
});

test('yazılan harita geçerli biçimde ve & kaçırılmış', () => {
  const x = haritaYaz(['https://ysfdurak.github.io/a/?x=1&y=2']);
  assert.match(x, /^<\?xml version="1.0" encoding="UTF-8"\?>/);
  assert.match(x, /&amp;y=2/);
  assert.equal(adresleriAyikla(x).length, 1);
});

test('yedek listede yeterli adres var', () => {
  const satirlar = readFileSync(new URL('../src/data/kesit-adresleri.txt', import.meta.url), 'utf8')
    .split('\n').filter((s) => s.startsWith('https://ysfdurak.github.io/'));
  assert.ok(satirlar.length >= 100, `yalnız ${satirlar.length} adres`);
});

test('derleme çıktısı: sitemap-kesit.xml üretildi ve dizine bağlı', { skip: !existsSync('dist/sitemap-index.xml') }, () => {
  const kesit = readFileSync('dist/sitemap-kesit.xml', 'utf8');
  assert.ok(adresleriAyikla(kesit).length >= 100);
  assert.match(readFileSync('dist/sitemap-index.xml', 'utf8'), /https:\/\/ysfdurak\.com\/sitemap-kesit\.xml/);
});
