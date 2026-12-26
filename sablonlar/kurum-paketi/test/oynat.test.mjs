// node --test sablonlar/kurum-paketi/test/oynat.test.mjs
// Hata defteri "Ölçüm iş kuralı reddini hata saydı" (Zimmet kurum, Aralık 2026): oynatıcı reddedilen teslimin iadesini
// yine gönderiyordu ve sunucunun doğru 409'u "hata" sayılıyordu; 1000 sanal kullanıcı da aynı sicille giriyordu.
// Bu test yuk/oynat.mjs'i sahte bir sunucuya karşı gerçekten çalıştırır.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { createServer } from 'node:http';
import { execFile } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const OYNAT = new URL('../yuk/oynat.mjs', import.meta.url).pathname;

function sunucu() {
  const goren = { teslimSicil: [], iade: 0, liste: 0 };
  const srv = createServer((req, res) => {
    let govde = '';
    req.on('data', (c) => (govde += c));
    req.on('end', () => {
      const json = (o, durum = 200) => { res.writeHead(durum, { 'content-type': 'application/json' }); res.end(JSON.stringify(o)); };
      if (req.method === 'GET' && req.url === '/api/liste') { goren.liste++; return json([]); }
      if (req.method === 'POST' && req.url === '/api/teslim') { goren.teslimSicil.push(JSON.parse(govde).sicil); return json({ tamam: false, neden: 'ekipman başkasında' }); }
      if (req.method === 'POST' && req.url === '/api/iade') { goren.iade++; return json({ hata: 'zaten iade edilmiş' }, 409); }
      json({ hata: 'yok' }, 404);
    });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok({ srv, goren, adres: `http://127.0.0.1:${srv.address().port}` })));
}

// Tek çalışanla alınmış kayıt: liste → teslim (kayıtta başarılı) → iade → liste
function har(adres) {
  const t = Date.parse('2026-12-01T09:00:00Z');
  const e = (i, method, yol, yanit, govde) => ({
    startedDateTime: new Date(t + i * 1000).toISOString(),
    request: { method, url: adres + yol, ...(govde ? { postData: { mimeType: 'application/json', text: JSON.stringify(govde) } } : {}) },
    response: { status: 200, content: { mimeType: 'application/json', text: JSON.stringify(yanit) } },
  });
  return { log: { entries: [
    e(0, 'GET', '/api/liste', []),
    e(1, 'POST', '/api/teslim', { tamam: true }, { sicil: '20042', ekipman: 'FL-01' }),
    e(2, 'POST', '/api/iade', { ok: true }, { sicil: '20042', ekipman: 'FL-01' }),
    e(3, 'GET', '/api/liste', []),
  ] } };
}

test('oynat: iş kuralı reddi hata sayılmaz, bağımlı yazma gönderilmez, okumalar sürer, kişiler ayrı', async () => {
  const { srv, goren, adres } = await sunucu();
  const dizin = mkdtempSync(join(tmpdir(), 'oynat-'));
  const harDosyasi = join(dizin, 'kayit.har'), cikti = join(dizin, 'rapor.json');
  writeFileSync(harDosyasi, JSON.stringify(har(adres)));
  try {
    await new Promise((ok, red) => execFile(process.execPath, [OYNAT, '--har', harDosyasi, '--adres', adres, '--kullanici', '3', '--yayilma', '0',
      '--hiz', '1000', '--kisi', 'sicil=20001-20003', '--ret-alani', '/api/teslim>tamam', '--cikti', cikti], { timeout: 20_000 },
    (err, out, hata) => (err ? red(new Error(err.message + '\n' + out + hata)) : ok())));
    const r = JSON.parse(readFileSync(cikti, 'utf8'));
    assert.equal(r.hata, 0, 'iş kuralı reddi hata sayıldı: ' + JSON.stringify(r.uclar));
    assert.equal(r.ret, 3, 'her sanal kullanıcının teslimi ret olarak sayılmalı');
    assert.equal(r.atlanan, 3, 'reddedilen teslimin iadesi atlanmalı');
    assert.equal(goren.iade, 0, 'sunucu iade isteği görmemeli (gerçek ekranda o düğme yok)');
    assert.equal(goren.liste, 6, 'okumalar atlanmamalı: yük düşmesin');
    assert.equal(r.istek, 9, 'istek sayısı: 3 kullanıcı × (2 okuma + 1 teslim)');
    assert.deepEqual([...goren.teslimSicil].sort(), ['20001', '20002', '20003'], '--kisi her sanal kullanıcıya ayrı sicil vermeli');
  } finally { srv.close(); }
});

// Nabız (17 Aralık 2026): kayıttaki etiket ve duruş her turda aynen gönderiliyordu; sunucunun haklı 409'ları gece raporunda %5 hata oldu.
test('oynat: =durum reddi sonraki yazmaları durdurmaz; --yeni-metin her istekte ayrı metin gönderir', async () => {
  const goren = { durus: 0, kontrol: 0, metin: [] };
  const srv = createServer((req, res) => {
    let govde = '';
    req.on('data', (c) => (govde += c));
    req.on('end', () => {
      const json = (o, durum = 200) => { res.writeHead(durum, { 'content-type': 'application/json' }); res.end(JSON.stringify(o)); };
      const aciklama = JSON.parse(govde).aciklama;
      if (req.url === '/v1/durus') { goren.durus++; return goren.durus > 1 ? json({ hata: 'çakışıyor' }, 409) : json({}, 201); }
      if (req.url === '/v1/etiket') { const var_ = goren.metin.includes(aciklama); goren.metin.push(aciklama); return var_ ? json({ hata: 'benzer' }, 409) : json({}, 201); }
      goren.kontrol++; json({}, 201);
    });
  });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
  const adres = `http://127.0.0.1:${srv.address().port}`;
  const e = (i, yol, govde) => ({ startedDateTime: new Date(Date.parse('2026-12-01T09:00:00Z') + i * 1000).toISOString(),
    request: { method: 'POST', url: adres + yol, postData: { mimeType: 'application/json', text: JSON.stringify(govde) } }, response: { status: 201, content: { mimeType: 'application/json', text: '{}' } } });
  const dizin = mkdtempSync(join(tmpdir(), 'oynat-')), dosya = join(dizin, 'kayit.har'), cikti = join(dizin, 'rapor.json');
  writeFileSync(dosya, JSON.stringify({ log: { entries: [e(0, '/v1/durus', { aciklama: 'Hat yavaşladı' }), e(1, '/v1/etiket', { aciklama: 'Yağ izi' }), e(2, '/v1/kontrol', { aciklama: null })] } }));
  try {
    await new Promise((ok, red) => execFile(process.execPath, [OYNAT, '--har', dosya, '--adres', adres, '--kullanici', '1', '--yayilma', '0', '--tur', '3',
      '--hiz', '1000', '--ret-alani', '/v1/durus>=409', '--yeni-metin', 'aciklama', '--cikti', cikti], { timeout: 20_000 },
    (err, out, hata) => (err ? red(new Error(err.message + '\n' + out + hata)) : ok())));
    const r = JSON.parse(readFileSync(cikti, 'utf8'));
    assert.equal(r.hata, 0, JSON.stringify(r.uclar));
    assert.equal(r.ret, 2, 'çakışan iki duruş ret sayılmalı');
    assert.equal(r.atlanan, 0, 'bağımsız redden sonra yazmalar sürmeli');
    assert.equal(goren.kontrol, 3);
    assert.equal(new Set(goren.metin).size, 3, 'her turda ayrı metin');
    assert.ok(goren.metin.every((m) => m.startsWith('Yağ izi')));
  } finally { srv.close(); }
});

// Emanet kurum (24 Aralık 2026): kayıt her turda baştan oynatıldığı için her sanal kullanıcı 10 dakikada 3 kez şifreyle
// giriyordu; 1000 kişiye 3000 şifre özeti (scrypt) gerçekteki yükün üç katıydı. Gerçek çalışan vardiyada bir kez girer.
test('oynat: --giris ile oturum sürdükçe giriş yinelenmez; çıkış çerezi silerse sonraki turda yine girilir', async () => {
  const goren = { giris: 0, okuma: 0, yetkisiz: 0 };
  const srv = createServer((req, res) => {
    let govde = '';
    req.on('data', (c) => (govde += c));
    req.on('end', () => {
      const json = (o, durum = 200, ek = {}) => { res.writeHead(durum, { 'content-type': 'application/json', ...ek }); res.end(JSON.stringify(o)); };
      if (req.method === 'POST' && req.url === '/api/oturum') {
        if (JSON.parse(govde || '{}').islem === 'cikis') return json({ kim: null }, 200, { 'set-cookie': 'o=; Max-Age=0; Path=/' });
        goren.giris++; return json({ kim: 'a' }, 200, { 'set-cookie': `o=jeton${goren.giris}; Path=/; HttpOnly` });
      }
      if (req.method === 'GET' && req.url === '/api/liste') {
        if (!/(^|; )o=jeton/.test(req.headers.cookie || '')) { goren.yetkisiz++; return json({ hata: 'giriş gerekli' }, 401); }
        goren.okuma++; return json([]);
      }
      json({ hata: 'yok' }, 404);
    });
  });
  const adres = await new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(`http://127.0.0.1:${srv.address().port}`)));
  const t = Date.parse('2026-12-01T09:00:00Z');
  const e = (i, method, yol, govde, cerez) => ({
    startedDateTime: new Date(t + i * 1000).toISOString(),
    request: { method, url: adres + yol, ...(govde ? { postData: { mimeType: 'application/json', text: JSON.stringify(govde) } } : {}) },
    response: { status: 200, headers: cerez ? [{ name: 'Set-Cookie', value: cerez }] : [], content: { mimeType: 'application/json', text: '{}' } },
  });
  const kos = async (girdiler, ek) => {
    const dizin = mkdtempSync(join(tmpdir(), 'oynat-giris-'));
    const harDosyasi = join(dizin, 'kayit.har'), cikti = join(dizin, 'rapor.json');
    writeFileSync(harDosyasi, JSON.stringify({ log: { entries: girdiler } }));
    await new Promise((ok, red) => execFile(process.execPath, [OYNAT, '--har', harDosyasi, '--adres', adres, '--kullanici', '2', '--yayilma', '0',
      '--hiz', '1000', '--tur', '3', ...ek, '--cikti', cikti], { timeout: 20_000 }, (err, out, hata) => (err ? red(new Error(err.message + '\n' + out + hata)) : ok())));
    return JSON.parse(readFileSync(cikti, 'utf8'));
  };
  try {
    const giris = e(0, 'POST', '/api/oturum', { islem: 'giris', sifre: 'x' }, 'o=kayit; Path=/; HttpOnly');
    const okuma = [e(1, 'GET', '/api/liste'), e(2, 'GET', '/api/liste')];
    let r = await kos([giris, ...okuma], ['--giris', 'POST /api/oturum']);
    assert.equal(goren.giris, 2, 'her sanal kullanıcı bir kez girmeli (3 turda 2 kullanıcı: 2 giriş, eskisi 6)');
    assert.equal(r.giris_atlanan, 4);
    assert.equal(goren.okuma, 12, 'okumalar her turda sürmeli');
    assert.equal(r.hata, 0, 'atlanan girişten sonra oturum çerezi kullanılmaya devam etmeli');

    Object.assign(goren, { giris: 0, okuma: 0 });
    const cikis = e(3, 'POST', '/api/oturum', { islem: 'cikis' }, 'o=; Max-Age=0; Path=/');
    r = await kos([giris, ...okuma, cikis], ['--giris', 'POST /api/oturum']);
    assert.equal(goren.giris, 6, 'kayıtta çıkış varsa çerez silinir, her turda yeniden girilir');
    assert.equal(r.giris_atlanan, 0);

    Object.assign(goren, { giris: 0, okuma: 0 });
    await kos([giris, ...okuma], []);
    assert.equal(goren.giris, 6, '--giris verilmezse eski davranış: her turda giriş');
    assert.equal(goren.yetkisiz, 0);
  } finally { srv.close(); }
});
