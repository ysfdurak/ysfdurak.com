// Derlenmiş sitede (dist/) arama görünürlüğünü koruyan iç bağlantı kuralları.
// 26 Aralık 2026: Türkçe ana sayfa rehberlere yalnız küme başlığı üzerinden bağlanıyordu; Search Console'da
// 33 Türkçe rehberin 22'si "Tarandı, dizine eklenmedi" durumundaydı (İngilizce ana sayfa hepsine doğrudan bağlıydı).
//
// Kullanım: npm run build && node --test scripts/ic-baglanti.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const DIST = new URL('../dist/', import.meta.url).pathname;
const oku = (yol) => readFileSync(join(DIST, yol), 'utf8');
const rehberler = (klasor) =>
  readdirSync(join(DIST, klasor), { withFileTypes: true }).filter((d) => d.isDirectory() && existsSync(join(DIST, klasor, d.name, 'index.html'))).map((d) => d.name);

test('dist/ var', () => assert.ok(existsSync(DIST), 'önce npm run build'));

for (const [ana, klasor] of [['tr/index.html', 'tr/rehber'], ['en/index.html', 'en/guides']]) {
  test(`${ana}: her rehbere doğrudan bağlantı var`, () => {
    const html = oku(ana);
    const adlar = rehberler(klasor);
    assert.ok(adlar.length >= 15, `${klasor} altında beklenenden az rehber: ${adlar.length}`);
    const eksik = adlar.filter((ad) => !html.includes(`href="/${klasor}/${ad}/"`));
    assert.deepEqual(eksik, [], `ana sayfadan bağlantısı olmayan rehber: ${eksik.join(', ')}`);
  });

  test(`${klasor}: her rehberde gezinti yolu (BreadcrumbList) üç basamaklı ve adresi doğru`, () => {
    for (const ad of rehberler(klasor)) {
      const html = oku(`${klasor}/${ad}/index.html`);
      const m = html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s);
      assert.ok(m, `${ad}: JSON-LD yok`);
      const cizge = JSON.parse(m[1])['@graph'] ?? [];
      assert.ok(cizge.some((x) => x['@type'] === 'Article'), `${ad}: Article yok`);
      const yol = cizge.find((x) => x['@type'] === 'BreadcrumbList');
      assert.ok(yol, `${ad}: BreadcrumbList yok`);
      assert.equal(yol.itemListElement.length, 3, ad);
      assert.equal(yol.itemListElement[2].item, `https://ysfdurak.com/${klasor}/${ad}/`, ad);
      assert.equal(yol.itemListElement[1].item, `https://ysfdurak.com/${klasor}/`, ad);
    }
  });
}

test('Search Console 404 listesindeki eski proje adresleri yönlendiriliyor ve hedef var', () => {
  const kurallar = oku('_redirects').split('\n').map((l) => l.trim().split(/\s+/)).filter((p) => p.length >= 2 && !p[0].startsWith('#'));
  for (const eski of ['/tr/projeler/wdl-warehouse-decision-lab/', '/tr/projeler/toplama-rotasi-secimi/', '/en/projects/butce-sapma-otomasyonu/']) {
    const k = kurallar.find((p) => p[0] === eski);
    assert.ok(k, `${eski} için yönlendirme yok`);
    assert.ok(existsSync(join(DIST, k[1], 'index.html')), `${eski} → ${k[1]} hedefi derlemede yok`);
  }
});
