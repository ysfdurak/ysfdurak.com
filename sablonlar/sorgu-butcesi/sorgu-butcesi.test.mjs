// Sorgu bütçesi şablonu: sayaç sürücülerden doğru sayar, denetim N+1'i, aşımı, eksik ve gevşek bütçeyi yakalar.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { DatabaseSync, StatementSync } from 'node:sqlite';
import { sorguSayaci, nodeSqliteSay, betterSqlite3Say, pgSay, butceDenetle, butceOku } from './sorgu-butcesi.mjs';

/** Küçük örnek uygulama: kisi (2 ya da 50) ve her kişiye iki görev. */
function alan(buyuk) {
  const db = new DatabaseSync(':memory:');
  db.exec('CREATE TABLE kisi (id INTEGER PRIMARY KEY, ad TEXT); CREATE TABLE gorev (id INTEGER PRIMARY KEY, kisi INTEGER, ad TEXT)');
  const k = db.prepare('INSERT INTO kisi (ad) VALUES (?)'), g = db.prepare('INSERT INTO gorev (kisi, ad) VALUES (?, ?)');
  for (let i = 0; i < (buyuk ? 50 : 2); i++) { const id = k.run(`k${i}`).lastInsertRowid; g.run(id, 'a'); g.run(id, 'b'); }
  return {
    // Satır başına sorgu: kişi sayısı kadar görev sorgusu
    yavas: () => db.prepare('SELECT * FROM kisi').all().map((x) => ({ ...x, gorev: db.prepare('SELECT ad FROM gorev WHERE kisi = ?').all(x.id) })),
    // Tek sorgu + haritadan bakma
    hizli: () => {
      const gorevler = Map.groupBy(db.prepare('SELECT kisi, ad FROM gorev').all(), (r) => r.kisi);
      return db.prepare('SELECT * FROM kisi').all().map((x) => ({ ...x, gorev: gorevler.get(x.id) ?? [] }));
    },
    yaz: () => { db.exec('BEGIN'); db.prepare("INSERT INTO kisi (ad) VALUES ('yeni')").run(); db.exec('COMMIT'); },
    db,
  };
}

test('node:sqlite: deyimler ve exec sayılır, BEGIN/COMMIT sayılmaz; kaldir() geri alır', async () => {
  const s = sorguSayaci();
  await nodeSqliteSay(s);
  try {
    const a = alan(false);
    assert.equal(s.olc(() => a.yavas()), 3);
    assert.equal(s.olc(() => a.hizli()), 2);
    assert.equal(s.olc(() => a.yaz()), 1);
    assert.equal(s.olc(() => a.db.exec('DELETE FROM gorev')), 1);
    assert.equal(s.olc(() => [...a.db.prepare('SELECT 1').iterate()]), 1);
    assert.equal(await s.olc(async () => { await null; a.hizli(); }), 2, 'söz dönen işlev de sayılır');
    assert.throws(() => s.yama(StatementSync.prototype, ['all'], () => ''), /zaten sarılı/);
  } finally { s.kaldir(); }
  const a = alan(false), n = s.n;
  a.yavas();
  assert.equal(s.n, n, 'kaldir() sonrası sayılmaz');
});

test('denetim: satır başına sorgu kırmızı, düzeltilmiş uç yeşil; en çok yinelenen sorgu iletide', async () => {
  const s = sorguSayaci();
  await nodeSqliteSay(s);
  try {
    const r = await butceDenetle({ sayac: s, kur: alan, uclar: { yavas: (o) => o.yavas(), hizli: (o) => o.hizli() }, butce: { yavas: 4, hizli: 3 } });
    assert.deepEqual(r.olcum.map((o) => [o.ad, o.kucuk, o.buyuk]), [['yavas', 3, 51], ['hizli', 2, 2]]);
    assert.equal(r.hatalar.length, 1);
    assert.match(r.hatalar[0], /^yavas: küçük veride 3, büyük veride 51 sorgu: sayı veriyle büyüyor/);
    assert.match(r.hatalar[0], /50× SELECT ad FROM gorev WHERE kisi = \?/);
  } finally { s.kaldir(); }
});

test('denetim: aşım, eksik bütçe, ölçülmeyen bütçe, gevşek bütçe, gerekçesiz pay', async () => {
  const s = sorguSayaci();
  await nodeSqliteSay(s);
  try {
    const kur = (buyuk) => alan(buyuk);
    const h = async (uclar, butce) => (await butceDenetle({ sayac: s, kur, uclar, butce })).hatalar;
    assert.match((await h({ hizli: (o) => o.hizli() }, { hizli: 1 }))[0], /hizli: 2 sorgu, bütçe 1/);
    assert.match((await h({ hizli: (o) => o.hizli() }, {}))[0], /hizli: bütçe dosyasında yok \(küçük veride 2 sorgu\)/);
    assert.match((await h({ hizli: (o) => o.hizli() }, { hizli: 3, eski: 4 }))[0], /eski: bütçe dosyasında var ama ölçülmüyor/);
    assert.match((await h({ hizli: (o) => o.hizli() }, { hizli: 9 }))[0], /hizli: bütçe gevşek \(2 sorgu, bütçe 9\); bütçeyi 3 yap/);
    assert.deepEqual(await h({ hizli: (o) => o.hizli() }, { hizli: 5 }), [], '2 + 3 gevşek sayılmaz');
    assert.deepEqual(await h({ yavas: (o) => o.yavas() }, { yavas: { en_cok: 4, pay: 48, neden: 'sayfalı değil, deneme' } }), []);
    assert.match((await h({ yavas: (o) => o.yavas() }, { yavas: { en_cok: 4, pay: 48 } }))[0], /pay 48 gerekçesiz/);
    assert.deepEqual(await h([['dizi', (o) => o.hizli()]], { dizi: 3 }), [], 'uçlar dizi olarak da verilir');
  } finally { s.kaldir(); }
});

test('sar(): depo nesnesinin yöntemleri sayılır, asıl nesne değişmez', () => {
  const s = sorguSayaci();
  const store = { all: (sql) => [sql], get: (sql) => sql, run: () => 1, ad: 'depo' };
  const sayan = s.sar(store);
  assert.equal(s.olc(() => { sayan.all('SELECT 1'); sayan.get('SELECT 2'); sayan.run('COMMIT'); }), 2);
  assert.equal(sayan.ad, 'depo');
  assert.deepEqual(sayan.all('x'), ['x']);
  assert.equal(s.olc(() => store.all('SELECT 1')), 0);
  assert.throws(() => s.sar(store, ['yok']), /işlev değil/);
});

test('better-sqlite3 ve pg bağlayıcıları prototipten sayar', async () => {
  class Deyim { constructor(source) { this.source = source; } all() { return []; } get() {} run() {} *iterate() {} }
  class Database { constructor() {} prepare(sql) { return new Deyim(sql); } exec() {} close() {} }
  const s = sorguSayaci();
  betterSqlite3Say(s, Database);
  const db = new Database();
  assert.equal(s.olc(() => { db.prepare('SELECT a').all(); db.prepare('SELECT b').get(); db.exec('BEGIN'); }), 2);
  assert.deepEqual(s.enCok(), [['SELECT a', 1], ['SELECT b', 1]]);
  class Client { async query() { return { rows: [] }; } }
  pgSay(s, { Client });
  const c = new Client();
  assert.equal(await s.olc(async () => { await c.query('SELECT 1'); await c.query({ text: 'SELECT 2' }); }), 2);
  s.kaldir();
  assert.equal(await s.olc(async () => { await c.query('SELECT 1'); db.prepare('x').all(); }), 0);
});

test('butceOku: uclar nesnesi zorunlu', () => {
  const d = mkdtempSync(join(tmpdir(), 'sb-'));
  writeFileSync(join(d, 'a.json'), JSON.stringify({ uclar: { 'GET /api/pano': 5 } }));
  writeFileSync(join(d, 'b.json'), JSON.stringify({ pano: 5 }));
  assert.deepEqual(butceOku(join(d, 'a.json')), { 'GET /api/pano': 5 });
  assert.throws(() => butceOku(join(d, 'b.json')), /"uclar" nesnesi yok/);
});
