import { test } from 'node:test';
import assert from 'node:assert/strict';
import { isaretOku, maddeler, bitenleriCikar, prBlogu, blokYerlestir, isAdi, BLOK_BASI, BLOK_SONU } from './yapilacaklar-kural.mjs';

test('işaretler okunur, bozuk işaret hata olarak döner', () => {
  assert.deepEqual(isaretOku('- x <!-- oto: pr ysfdurak/kalkan#46 -->'), { tur: 'pr', sahip: 'ysfdurak', depo: 'kalkan', no: 46 });
  assert.deepEqual(isaretOku('- x <!-- oto: depo ysfdurak/otopano -->'), { tur: 'depo', sahip: 'ysfdurak', depo: 'otopano' });
  assert.deepEqual(isaretOku('- x <!-- oto: calisma ysfdurak/sorgu-haritasi surum.yml sonra=2026-12-01 -->'),
    { tur: 'calisma', sahip: 'ysfdurak', depo: 'sorgu-haritasi', akis: 'surum.yml', sonra: '2026-12-01' });
  assert.equal(isaretOku('- işaretsiz madde'), null);
  assert.ok(isaretOku('- x <!-- oto: pr kalkan 46 -->').hata);
});

test('madde girintili devam satırlarıyla birlikte tek blok sayılır', () => {
  const m = maddeler('## A\n\n- bir\n  devam\n  - alt\n- iki\n\nmetin');
  assert.equal(m.length, 2);
  assert.equal(m[0].metin, '- bir\n  devam\n  - alt');
});

test('biten madde devamıyla silinir; bakılamayan ve işaretsiz madde kalır', async () => {
  const md = '## GitHub\n\n- **Otopano** aç <!-- oto: depo ysfdurak/otopano -->\n  ayrıntı\n- elle iş\n- sürüm <!-- oto: calisma ysfdurak/s surum.yml -->\n';
  const r = await bitenleriCikar(md, async (i) => (i.tur === 'depo' ? true : null));
  assert.equal(r.metin, '## GitHub\n\n- elle iş\n- sürüm <!-- oto: calisma ysfdurak/s surum.yml -->\n');
  assert.deepEqual(r.silinen, ['Otopano aç']);
  assert.equal(r.bakilamayan.length, 1);
});

test('maddesi kalmayan alt başlığa "açık iş yok" yazılır', async () => {
  const md = '### Telefon\n\n- dene <!-- oto: pr a/b#1 -->\n\n### Sunucu\n\n- elle\n';
  const r = await bitenleriCikar(md, async () => true);
  assert.equal(r.metin, '### Telefon\n\nŞu an açık iş yok.\n\n### Sunucu\n\n- elle\n');
});

test('PR bloğu: aynı iş tek satırda gruplanır, durum özeti ve kırmızı işareti, Dependabot ayrı (21 Aralık)', () => {
  const p = (depo, no, baslik, acildi, ek = {}) => ({ depo, no, baslik, url: `u/${depo}/${no}`, acildi, yazar: 'ysfdurak', taslak: false, dal: '', ...ek });
  const b = prBlogu([
    p('sorgu-haritasi', 50, 'Sürüm 0.8.2: MCP parametre açıklamaları', '2026-12-20T17:00:00Z', { durum: 'yesil' }),
    p('kiyas', 28, 'Sürüm 0.2.1: MCP parametre açıklamaları', '2026-12-20T17:05:00Z', { durum: 'kirmizi' }),
    p('pusula-is-takip', 85, 'Açılış kayması [LCP]', '2026-12-20T16:00:00Z', { durum: 'yesil' }),
    p('kalkan', 50, 'Ekran testi', '2026-12-21T08:00:00Z', { dal: 'ortak/ekran', durum: 'bekliyor' }),
    p('zimmet', 51, 'Ekran testi şablonu', '2026-12-21T08:01:00Z', { dal: 'ortak/ekran', durum: 'yesil' }),
    p('nabiz-analiz', 19, 'Bump fastapi', '2026-12-16T20:00:00Z', { yazar: 'dependabot[bot]' }),
  ], ['istatistik']);
  const s = b.split('\n');
  assert.equal(s[0], BLOK_BASI);
  assert.match(s[1], /\(6 PR, 4 iş\)/);
  assert.equal(s[2], '  - [pusula-is-takip #85](u/pusula-is-takip/85) · Açılış kayması LCP · 20 Ara · 1 yeşil');
  assert.equal(s[3], '  - **MCP parametre açıklamaları** · 2 depo (1 yeşil, 1 kırmızı) · 20 Ara: [kiyas #28](u/kiyas/28) ❌, [sorgu-haritasi #50](u/sorgu-haritasi/50)');
  assert.match(s[4], /^  - \*\*Ekran testi\*\* · 2 depo \(1 yeşil, 1 test sürüyor\) · 21 Ara: \[kalkan #50\].*\[zimmet #51\]/, 'aynı dal başlık farklı olsa da tek iş');
  assert.match(s[5], /^  - \*\*Dependabot\*\* · 1 PR.*nabiz-analiz #19/);
  assert.match(s[6], /bakılamayan depolar: istatistik/);
  assert.equal(s.at(-1), BLOK_SONU);
  assert.match(prBlogu([]), /Açık PR yok/);
});

test('iş adı: sürüm öneki ve PR numarası atılır', () => {
  assert.equal(isAdi('Sürüm 1.4.2: MCP parametre açıklamaları'), 'MCP parametre açıklamaları');
  assert.equal(isAdi('v2.0 - Yeni ekran (#12)'), 'Yeni ekran');
  assert.equal(isAdi('Ekran testi'), 'Ekran testi');
});

test('blok yerleştirme yalnız işaretler arasını değiştirir; işaret yoksa hata', () => {
  const md = `önce\n${BLOK_BASI}\neski\n${BLOK_SONU}\nsonra`;
  assert.equal(blokYerlestir(md, `${BLOK_BASI}\nyeni\n${BLOK_SONU}`), `önce\n${BLOK_BASI}\nyeni\n${BLOK_SONU}\nsonra`);
  assert.throws(() => blokYerlestir('işaretsiz', 'x'));
});
