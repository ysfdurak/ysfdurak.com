import { test } from 'node:test';
import assert from 'node:assert/strict';
import { isaretOku, maddeler, bitenleriCikar, prBlogu, blokYerlestir, BLOK_BASI, BLOK_SONU } from './yapilacaklar-kural.mjs';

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

test('PR bloğu: eskiden yeniye, Dependabot ayrı, yaş değil tarih (her gün aynı çıktı)', () => {
  const p = (depo, no, acildi, yazar = 'ysfdurak') => ({ depo, no, baslik: `B${no} [x]`, url: `u/${no}`, acildi, yazar, taslak: false });
  const b = prBlogu([p('kalkan', 46, '2026-12-19T19:00:00Z'), p('nabiz-analiz', 19, '2026-12-16T20:00:00Z', 'dependabot[bot]'), p('aday', 69, '2026-12-17T16:00:00Z')], ['istatistik']);
  const s = b.split('\n');
  assert.equal(s[0], BLOK_BASI);
  assert.match(s[1], /Açık PR'lar \(3\)/);
  assert.equal(s[2], '  - [aday #69](u/69) · B69 x · 17 Ara');
  assert.equal(s[3], '  - [kalkan #46](u/46) · B46 x · 19 Ara');
  assert.match(s[4], /Dependabot/);
  assert.match(s[5], /nabiz-analiz #19.*16 Ara/);
  assert.match(s[6], /bakılamayan depolar: istatistik/);
  assert.equal(s.at(-1), BLOK_SONU);
  assert.match(prBlogu([]), /Açık PR yok/);
});

test('blok yerleştirme yalnız işaretler arasını değiştirir; işaret yoksa hata', () => {
  const md = `önce\n${BLOK_BASI}\neski\n${BLOK_SONU}\nsonra`;
  assert.equal(blokYerlestir(md, `${BLOK_BASI}\nyeni\n${BLOK_SONU}`), `önce\n${BLOK_BASI}\nyeni\n${BLOK_SONU}\nsonra`);
  assert.throws(() => blokYerlestir('işaretsiz', 'x'));
});
