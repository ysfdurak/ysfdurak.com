// Sitedeki iddialar tek kaynaktan mı? Aynı gerçek iki yerde elle yazılınca ayrışıyordu
// (test sayısı 22/43 ve 89/90, "yalnız Pusula ölçüldü", ölçülen uygulama listesi; 16 Aralık 2026).
// Çalıştırma: node --test scripts/iddialar.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { PLATFORM, PROJECTS } from '../src/data/projects.ts';
import { DURUM } from '../src/data/durum.ts';
import { GUVENCE, testSayisi } from '../src/data/guvence.ts';
import { eslesir, sade } from '../src/data/sade.ts';

const oku = (p) => readFileSync(p, 'utf8');
const dosyalar = readdirSync('src', { recursive: true }).map((x) => `src/${x}`).filter((x) => /\.(ts|astro|md)$/.test(x));
const rota = JSON.parse(oku('src/data/rota.json')).projeler, kapsam = JSON.parse(oku('sunucu/olcum/kapsam.json'));

test('Otomatik test sayısı yalnız guvence.ts’te elle yazılır', () => {
  const desen = /\b\d{2,4} (?:(?:otomatik|birim|Python) test|test(?:s run| çalışır|s? geçti|s pass)|(?:automated|Python|unit) tests)|value: \{? ?(?:tr: )?'\d+(?: tests?)?',[^\n]{0,60}(?:otomatik test|automated tests|her gönderimde)/;
  for (const d of dosyalar) {
    if (d === 'src/data/guvence.ts') continue;
    const m = oku(d).match(desen);
    assert.equal(m, null, `${d}: "${m?.[0]}" → testSayisi(slug) kullan`);
  }
  assert.ok(testSayisi('measure-sieve') > 0); assert.throws(() => testSayisi('yok'));
});

test('Nasıl çalışıyorum: ölçülen, pilot ve tarayıcı sayıları veriden gelir', () => {
  const s = oku('src/components/NasilCalisiyorum.astro');
  for (const x of [/yalnız Pusula/, /only Pusula/, /her sunucu uygulamasını/, /every server app/, /Kalkan, Nabız ve Emanet pilot/]) assert.doesNotMatch(s, x);
  for (const x of ["yukte('sirada')", '${pilotta}', "PLATFORM[p.hosting].includes('tarayici')"]) assert.ok(s.includes(x), x);
  // Ölçülen projenin "Bilinen sınır"ı "ölçülmedi" demez (Emanet, 22 Aralık 2026) ve ölçümün sayısı veride durur
  for (const [slug, g] of Object.entries(GUVENCE)) {
    if (g.yuk.durum !== 'gecti') continue;
    assert.ok(g.yuk.olcum?.ms > 0, `${slug}: yuk.olcum yok`);
    assert.doesNotMatch(DURUM[slug].sinir.tr, /ölçülmedi/, slug); assert.doesNotMatch(DURUM[slug].sinir.en, /not yet measured/i, slug);
  }
  const sunucuda = PROJECTS.filter((p) => !PLATFORM[p.hosting].includes('tarayici'));
  for (const p of sunucuda) assert.notEqual(GUVENCE[p.slug].yuk.durum, 'bilgi', `${p.slug}: sunucuda çalışıyor, "yük testi gerekmez" yazamaz`);
});

test('Her proje kullanıcı gibi denenir; Emanet kurum kipinin hatası gizlenmez', () => {
  for (const [slug, g] of Object.entries(GUVENCE)) assert.equal(g.deneme?.durum, 'gecti', slug);
  // Üst üste üç gece temiz çıkmadan bu satır ve metin değişmez (22 Aralık 2026: tek iyi ölçüm "hata yok" diye yayımlanmıştı)
  assert.match(GUVENCE.emanet.yuk.tr, /kurum kurulumu.*%11’i hata verdi/);
});

test('Rota ile Projeler aynı kümeyi gösterir; pilot metni demo sözü vermez', () => {
  for (const k of rota.filter((x) => x.proje && x.kume)) assert.equal(k.kume, PROJECTS.find((p) => p.slug === k.proje).category, k.id);
  const s = oku('src/components/RotaPage.astro');
  assert.doesNotMatch(s, /Demosu yayında|The demo is live/); assert.match(s, /\[\.\.\.KUMELER, YAN_KUME\]/);
});

test('Gizlilik politikası: ölçüm listeleri kapsam.json’dan, her deponun adı var', () => {
  const s = oku('src/components/PrivacyPage.astro'), ad = oku('src/data/olcum.ts');
  assert.equal(s.split('{olcum.acik}').length, 3); assert.equal(s.split('{olcum.kapali}').length, 3);
  for (const d of [...Object.keys(kapsam.olculen), ...Object.keys(kapsam.soz)]) assert.ok(ad.includes(`'${d}'`), d);
  // Rehber araçlarının tarayıcıda sakladığı her anahtar politikada geçer (TR ve EN)
  for (const [, k] of oku('public/js/kalite-araclari.js').matchAll(/ANAHTAR = '([^']+)'/g)) assert.equal(s.split(`<code>${k}</code>`).length, 3, k);
  // Pusula demo alanının iki süresi özet tabloda da ayrı yazılır
  assert.match(s, /app: 'Pusula'.*24 saat.*7 gün.*24 hours.*7 days/);
});

test('Video İş Etüdü: ölçülen uygulamanın yöntem sayfası ölçüm adresini gizlemez', () => {
  assert.ok('video-zaman-etudu' in kapsam.olculen);
  const s = oku('src/components/ZamanEtuduYontem.astro');
  assert.ok(s.split('olcum.ysfdurak.com').length >= 5); assert.doesNotMatch(s, /connect-src 'self'|Only the app's own files|yalnızca uygulamanın kendi dosyaları/);
});

// Hata defteri: "Yöntem sayfası uygulamanın eski formülünü anlatıyordu" (16 Aralık 2026)
test('Video İş Etüdü yöntem sayfası: iki tolerans formülü, makine adımı ve en az gözlem iki dilde', () => {
  const [tr, en] = oku('src/components/ZamanEtuduYontem.astro').split('<h1>Method and privacy</h1>');
  for (const x of ['Normal × (1 + tolerans ÷ 100)', 'Normal ÷ (1 − tolerans ÷ 100)', 'Türü "Makine"', 'ilk hedef 100', 'Makine ve bekleme adımına dinlenme payı eklenmez', 'tek çevrimlik etütte de']) assert.ok(tr.includes(x), x);
  for (const x of ['Normal × (1 + allowance ÷ 100)', 'Normal ÷ (1 − allowance ÷ 100)', 'type "Machine"', 'the first target is 100', 'No rest allowance is added to machine or waiting steps', 'also in a single-cycle study']) assert.ok(en.includes(x), x);
});

test('Video İş Etüdü tanıtımının kaynağı depoda', () => {
  const d = readdirSync('araclar/tanitim/is-etudu', { recursive: true }).map(String);
  for (const x of ['veri.mjs', 'cek.py', 'cekdar.py', 'film.py', 'dongu.py', 'tr.html', 'en.html', 'kareler/a.webp']) assert.ok(d.includes(x), x);
});

test('Arama kutuları: büyük/küçük ve Türkçe harf fark etmez, kendi küçültmesini yazan sayfa yok', () => {
  for (const [m, q] of [['NIOSH kaldırma', 'niosh'], ['Ishikawa', 'ishikawa'], ['Fine-Kinney', 'FINE'], ['Gürültü', 'gurultu'], ['Power BI ölçü', 'power bi'], ['Nabız', 'NABIZ'], ['Sırdaş', 'sirdas'], ['Kıyas', 'kiyas'], ['Video İş Etüdü', 'VIDEO']]) assert.ok(eslesir(sade(m), q), `${m} / ${q}`);
  assert.ok(!eslesir(sade('REBA'), 'niosh'));
  for (const d of dosyalar.filter((x) => x.endsWith('.astro'))) assert.ok(!/type="search"/.test(oku(d)) || !/toLocaleLowerCase/.test(oku(d)), d);
});

test('Açık temada yazı renkleri en az 4,5:1 (beyaz, soluk zemin ve kendi tonu üzerinde)', () => {
  const acik = oku('src/styles/global.css').match(/:root \{([\s\S]*?)\n\}/)[1];
  const d = (ad) => acik.match(new RegExp(`--${ad}: (#[0-9a-f]{6})`))[1];
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const L = (c) => { const [r, g, b] = c.map((x) => (x /= 255) <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const oran = (a, b) => { const [x, y] = [L(a), L(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
  const ton = (c, z, p) => c.map((v, i) => v * p + z[i] * (1 - p)), bg = rgb(d('bg')), soft = rgb(d('bg-soft'));
  for (const ad of ['ink', 'ink-soft', 'accent', 'ky-teal', 'ky-blue', 'ky-purple', 'ky-amber', 'ky-rose', 'd-canli', 'd-pilot', 'd-gelistiriliyor', 'd-beklemede']) {
    const c = rgb(d(ad));
    for (const z of [bg, soft, ton(c, bg, 0.14), ton(c, soft, 0.14)]) assert.ok(oran(c, z) >= 4.5, `--${ad}: ${oran(c, z).toFixed(2)}`);
  }
  for (const f of dosyalar.filter((x) => x.endsWith('.astro')).concat('src/styles/global.css')) assert.doesNotMatch(oku(f), /(?<![-\w])color: var\(--k\)/, `${f}: yazı rengi --ky olmalı`);
});

// Hata defteri: "Rehber örneği ölçülmüş gibi yazılmıştı" (18 Aralık 2026). Bir rehber bölümü "ölçüldü / measured"
// diyorsa aynı bölüm ya kaynağını (bağlantı ya da "gerçek vaka") ya da senaryo/varsayım olduğunu söylemeli.
test('Rehberde ölçüm iddiası kaynaklı ya da senaryo olarak işaretli', () => {
  const H = 'a-zçğıöşü', iddia = new RegExp(`(?<![${H}])(ölçüldü|ölçtük|ölçtüm)(?![${H}])|\\b(was|were) (timed|measured)\\b|\\bmeasured with\\b`, 'i');
  const dayanak = /\]\(https?:\/\/|gerçek vaka|real case|case study|senaryo|scenario|varsayım|assum/i;
  const kotu = [];
  for (const kok of ['src/pages/tr/rehber', 'src/pages/en/guides']) {
    for (const f of readdirSync(kok).filter((x) => x.endsWith('.md'))) {
      for (const b of oku(`${kok}/${f}`).split(/\n(?=## )/)) {
        const satir = b.split('\n').find((s) => iddia.test(s) && !/^\s*[-|]|^\*\*/.test(s));
        if (satir && !dayanak.test(b)) kotu.push(`${f}: ${satir.slice(0, 80)}`);
      }
    }
  }
  assert.deepEqual(kotu, [], 'ölçüm iddiasının kaynağını ya da "senaryo" notunu ekle');
});

// Rehberler arası metin içi bağlantı (18 Aralık 2026): sayfa altındaki "İlgili rehberler" kutusu dışında, her rehbere
// en az 2 başka rehberin metninden bağlantı gelmeli; bağlantılar var olan rehberlere gitmeli. Ekleme: scripts/rehber_bagla.py
test('Her rehbere en az 2 rehberden metin içi bağlantı gelir, kırık rehber bağlantısı yok', () => {
  for (const [kok, onek] of [['src/pages/tr/rehber', '/tr/rehber/'], ['src/pages/en/guides', '/en/guides/']]) {
    const adlar = readdirSync(kok).filter((x) => x.endsWith('.md')).map((x) => x.slice(0, -3));
    const gelen = Object.fromEntries(adlar.map((a) => [a, new Set()])), kirik = [];
    for (const a of adlar) {
      const g = oku(`${kok}/${a}.md`).replace(/^---\n[\s\S]*?\n---\n/, '');
      for (const [, h] of g.matchAll(new RegExp(`\\]\\(${onek.replaceAll('/', '\\/')}([a-z0-9-]+)\\/?[#)]`, 'g'))) {
        if (!(h in gelen)) kirik.push(`${a} → ${h}`); else if (h !== a) gelen[h].add(a);
      }
    }
    assert.deepEqual(kirik, [], `${kok}: kırık bağlantı`);
    const az = adlar.filter((a) => gelen[a].size < 2).map((a) => `${a} (${gelen[a].size})`);
    assert.deepEqual(az, [], `${kok}: 2'den az rehberden bağlantı alanlar; scripts/rehber_bagla.py ILISKI'ye cümle ekle`);
  }
});
