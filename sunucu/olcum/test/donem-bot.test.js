// Kısa dönemler (bugün, 3, 5 gün) ve eski bot ziyaretlerinin ayrılması (Aralık 2026).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { PGlite } from '@electric-sql/pglite';
import { kur, botTemizle, botTemizligi, genelOzet, projeOzeti, temizle } from '../src/depo.js';
import { anaSayfa, DONEMLER } from '../src/yonetim.js';

const yeniDb = async () => { const db = new PGlite(); await kur(db); return db; };
const ekle = (db, oturum, ad, at, { sure = null, ziyaretci = 'z-' + oturum, proje = 'ivme' } = {}) =>
  db.query(`INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, at) VALUES ($1,$2,$3,$4,'overview',$5, ${at})`,
    [proje, ziyaretci, oturum, ad, sure]);
const BUGUN = "date_trunc('day', now() AT TIME ZONE 'Europe/Istanbul') AT TIME ZONE 'Europe/Istanbul' + interval '1 minute'";
const DUN = "date_trunc('day', now() AT TIME ZONE 'Europe/Istanbul') AT TIME ZONE 'Europe/Istanbul' - interval '1 minute'";
const IKI_GUN_ONCE = "now() - interval '2 days'";

test('"Bugün" yalnız bugünün (TR) ziyaretini sayar; 3 gün dün ve önceki günü de kapsar', async () => {
  const db = await yeniDb();
  await ekle(db, 'b1', 'oturum:basla', BUGUN); await ekle(db, 'b1', 'sure', BUGUN, { sure: 20000 });
  await ekle(db, 'd1', 'oturum:basla', DUN); await ekle(db, 'd1', 'sure', DUN, { sure: 20000 });
  await ekle(db, 'i1', 'oturum:basla', IKI_GUN_ONCE); await ekle(db, 'i1', 'sure', IKI_GUN_ONCE, { sure: 20000 });
  const z = async (gun) => (await genelOzet(db, gun)).find((r) => r.proje === 'ivme')?.ziyaretci ?? 0;
  assert.equal(await z(1), 1);
  assert.equal(await z(3), 3);
  const s = await projeOzeti(db, 'ivme', 1);
  assert.equal(s.ziyaretci, 1);
  assert.equal(s.gunluk.length, 1);
  assert.equal((await projeOzeti(db, 'ivme', 5)).gunluk.length, 5);
  await db.close();
});

test('dönem seçimi: Bugün, 3, 5 gün ve eski dönemler', () => {
  assert.deepEqual(DONEMLER, [1, 3, 5, 7, 30, 90, 180]);
  const html = anaSayfa({}, [], 1);
  assert.match(html, /<a href="\/yonetim\?gun=1" class="secili">Bugün<\/a>/);
  assert.match(html, /gun=3">3 gün</);
  assert.match(html, /gun=5">5 gün</);
});

test('bot temizliği: etkileşimsiz eski oturumlar ayrılır, gerçek ve süren oturumlara dokunulmaz, geri alınabilir', async () => {
  const db = await yeniDb();   // kur() boş veride bir kez çalıştı: tekrar çalışması için zorla
  const ESKI = "now() - interval '3 hours'";
  // bot: yalnız açılış + ekran
  await ekle(db, 'bot1', 'oturum:basla', ESKI); await ekle(db, 'bot1', 'ekran', ESKI);
  await ekle(db, 'bot2', 'oturum:basla', ESKI);
  // gerçek: aktif süre var / işlem var / geri bildirim var
  await ekle(db, 'g1', 'oturum:basla', ESKI); await ekle(db, 'g1', 'sure', ESKI, { sure: 15000 });
  await ekle(db, 'g2', 'oturum:basla', ESKI); await ekle(db, 'g2', 'islem:create', ESKI);
  await ekle(db, 'g3', 'geri_bildirim', ESKI);
  // süren: son olay 1 saatten yeni
  await ekle(db, 'suren', 'oturum:basla', "now() - interval '5 minutes'");

  const once = await genelOzet(db, 7);
  assert.equal(once[0].oturum, 5);   // bot1, bot2, g1, g2, süren (geri bildirim oturum sayılmaz)
  const sonuc = await botTemizle(db, { zorla: true });
  assert.deepEqual({ olay: sonuc.olay, oturum: sonuc.oturum, proje: sonuc.proje }, { olay: 3, oturum: 2, proje: 1 });

  const kalan = (await db.query('SELECT DISTINCT oturum FROM olay ORDER BY 1')).rows.map((r) => r.oturum);
  assert.deepEqual(kalan, ['g1', 'g2', 'g3', 'suren']);
  assert.equal((await db.query('SELECT count(*)::int AS n FROM olay_bot')).rows[0].n, 3);
  const sonra = (await genelOzet(db, 7))[0];
  assert.equal(sonra.oturum, 3);   // geri_bildirim olayı oturum sayılmaz
  assert.ok(sonra.ortOturumSn > once[0].ortOturumSn, 'ortalama oturum süresi gerçeğe yaklaşır');

  // bir kez çalışır: bayrak varken yeni bir şey taşımaz
  await ekle(db, 'bot3', 'oturum:basla', ESKI);
  assert.equal(await botTemizle(db), null);
  assert.equal((await db.query("SELECT count(*)::int AS n FROM olay WHERE oturum = 'bot3'")).rows[0].n, 1);

  // panel notu
  assert.match(anaSayfa({}, [], 7, { botTemizligi: await botTemizligi(db) }), /Bot temizliği .*2 oturum \(3 olay\)/);

  // geri alma
  await db.query('INSERT INTO olay SELECT * FROM olay_bot'); await db.query('DELETE FROM olay_bot');
  assert.equal((await db.query("SELECT count(*)::int AS n FROM olay WHERE oturum IN ('bot1','bot2')")).rows[0].n, 3);

  // saklama süresi ayrılan kayıtlara da uygulanır
  await botTemizle(db, { zorla: true });
  await temizle(db, 0);
  assert.equal((await db.query('SELECT count(*)::int AS n FROM olay_bot')).rows[0].n, 0);
  await db.close();
});
