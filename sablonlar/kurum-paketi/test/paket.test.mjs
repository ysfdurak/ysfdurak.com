// node --test sablonlar/kurum-paketi/test/paket.test.mjs
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { csv, hucre } from '../node/csv.js';
import { imza, kancaAyari, kancaOlustur } from '../node/kanca.js';
import { adrestenState, oidcAyari, oidcOlustur, rolBul } from '../node/oidc.js';
import { sahteIdp } from './sahte-idp.mjs';

test('csv: BOM, noktalı virgül, CRLF, formül önleme, sayı', () => {
  assert.equal(hucre('=1+1'), "'=1+1");
  assert.equal(hucre('-ekipman'), "'-ekipman");
  assert.equal(hucre('@SUM(A1)'), "'@SUM(A1)");
  assert.equal(hucre(-5), '-5');
  assert.equal(hucre('-5'), '-5');
  assert.equal(hucre('1.250,75'), '1.250,75');
  assert.equal(hucre('-5+cmd|x'), "'-5+cmd|x");
  assert.equal(hucre(2.5), '2,5');
  assert.equal(hucre('a;b'), '"a;b"');
  assert.equal(hucre('dedi "x"'), '"dedi ""x"""');
  assert.equal(hucre('a\nb'), '"a\nb"');
  assert.equal(hucre(null), '');
  const m = csv(['Ad', 'Puan'], [['Şükrü', 3.5]]);
  assert.ok(m.startsWith('﻿Ad;Puan\r\n'));
  assert.ok(m.endsWith('Şükrü;3,5\r\n'));
});

test('csv: istek dili İngilizceyse virgül ayraç, noktalı ondalık', () => {
  globalThis.I18N_DIL = () => 'en';
  try {
    assert.equal(csv(['Name', 'Score', 'On'], [['Smith, J', 3.5, true], ['a;b', -2, false]]), '\ufeffName,Score,On\r\n"Smith, J",3.5,yes\r\na;b,-2,no\r\n');
    assert.equal(hucre('=1+1'), "'=1+1");
  } finally { delete globalThis.I18N_DIL; }
  assert.equal(csv(['Ad'], [[3.5]]), '\ufeffAd\r\n3,5\r\n');
});

test('kanca: kapalıyken gönderilmez, açıkken imzalı gider, hata olunca yeniden dener', async () => {
  assert.equal(kancaAyari({}).url, null);
  assert.ok(kancaAyari({ KANCA_URL: 'http://firma.test/x', KANCA_SIRRI: 'k' }).hatalar.length === 2);
  assert.equal(kancaOlustur({ url: null }).gonder('x', {}), null);
  const gelen = [];
  let say = 0;
  const zamanlananlar = [];
  const k = kancaOlustur({
    url: 'https://firma.test/kanca', sir: 's'.repeat(32), proje: 'deneme', surum: '1.0.0',
    fetchFn: async (u, o) => { say++; if (say === 1) return { ok: false, status: 503 }; gelen.push(o); return { ok: true }; },
    zamanla: (fn, ms) => { zamanlananlar.push(ms); fn(); return null; },
  });
  const id = k.gonder('dof_acildi', { no: 7 });
  await new Promise((r) => setTimeout(r, 20));
  assert.deepEqual(zamanlananlar, [1000]);
  assert.equal(gelen.length, 1);
  assert.equal(gelen[0].headers['x-olay-kimligi'], id);
  assert.equal(gelen[0].headers['x-imza'], imza('s'.repeat(32), gelen[0].body));
  assert.equal(JSON.parse(gelen[0].body).veri.no, 7);
});

test('kanca (kalıcı kuyruk): olay veritabanında bekler, yeniden başlatmada ve vadesinde yeniden denenir', async () => {
  const { DatabaseSync } = await import('node:sqlite');
  const depo = new DatabaseSync(':memory:');
  let t = 1_000_000;
  let ac = false;
  const gelen = [];
  const bekleyenIs = [];
  const ayar = {
    url: 'https://firma.test/kanca', sir: 's'.repeat(32), proje: 'deneme', surum: '1.0.0', depo, simdi: () => t, gunluk: () => {},
    fetchFn: async (u, o) => { if (!ac) return { ok: false, status: 503 }; gelen.push(JSON.parse(o.body)); return { ok: true }; },
    zamanla: (fn) => { bekleyenIs.push(fn); return null; },
  };
  const k1 = kancaOlustur(ayar);
  const id = k1.gonder('etiket_acildi', { no: 3 });
  await new Promise((r) => setTimeout(r, 20));
  assert.equal(k1.bekleyen().length, 1);
  assert.equal(k1.bekleyen()[0].deneme, 1);
  k1.kapat();
  // Sunucu yeniden başladı, alıcı açıldı: açılışta vadesi gelen olay gönderilir ve kuyruktan silinir
  ac = true;
  t += 1000;
  const k2 = kancaOlustur(ayar);
  await new Promise((r) => setTimeout(r, 20));
  assert.equal(gelen.length, 1);
  assert.equal(gelen[0].id, id);
  assert.equal(gelen[0].veri.no, 3);
  assert.equal(k2.bekleyen().length, 0);
  // 24 saat teslim edilemeyen olay "olu" işaretlenir ama silinmez
  ac = false;
  k2.gonder('etiket_acildi', { no: 4 });
  await new Promise((r) => setTimeout(r, 20));
  for (let i = 0; i < 8; i++) { t += 4 * 3_600_000; bekleyenIs.splice(0).forEach((fn) => fn()); const k = kancaOlustur(ayar); await new Promise((r) => setTimeout(r, 10)); k.kapat(); }
  const kalan = k2.bekleyen();
  assert.equal(kalan.length, 1);
  assert.equal(kalan[0].olu, 1);
  k2.kapat();
});

test('oidc: ayar denetimi ve grup → rol eşlemesi', () => {
  assert.equal(oidcAyari({}).acik, false);
  const a = oidcAyari({ OIDC_ISSUER: 'http://idp.firma.test', OIDC_ISTEMCI: 'x', OIDC_SIRRI: 'kisa' });
  assert.ok(a.hatalar.some((h) => h.includes('https')));
  assert.ok(a.hatalar.some((h) => h.includes('OIDC_SIRRI')));
  const b = oidcAyari({ OIDC_ISSUER: 'https://idp.firma.test/', OIDC_ISTEMCI: 'x', OIDC_SIRRI: '12345678', OIDC_ROLLER: 'ISG-Uzman=uzman, Herkes=calisan' });
  assert.deepEqual(b.hatalar, []);
  assert.equal(b.issuer, 'https://idp.firma.test');
  assert.equal(rolBul(['Herkes', 'ISG-Uzman'], b.esleme), 'uzman');
  assert.equal(rolBul(['Herkes'], b.esleme), 'calisan');
  assert.equal(rolBul(['Baska'], b.esleme), null);
});

async function akis(idp, { stateBoz = false, cerez } = {}) {
  const o = oidcOlustur({ issuer: idp.adres, istemci: idp.istemci, sir: idp.sir, donusUrl: 'http://127.0.0.1:1/donus' });
  const giris = await o.baslat();
  const r = await fetch(giris, { redirect: 'manual' });
  const geri = new URL(r.headers.get('location'));
  const state = stateBoz ? 'uydurma' : geri.searchParams.get('state');
  // Gerçekte çerezden gelir; burada girişi başlatan tarayıcıyı adrestenState taklit eder.
  return o.tamamla({ code: geri.searchParams.get('code'), state }, cerez === undefined ? (stateBoz ? state : adrestenState(giris)) : cerez);
}

test('oidc: gerçek akış (PKCE, istemci sırrı, nonce) ve olumsuz durumlar', async () => {
  const idp = await sahteIdp({ kullanici: { email: 'Ayse@Firma.test', groups: ['ISG-Uzman'] } });
  try {
    const k = await akis(idp);
    assert.equal(k.eposta, 'ayse@firma.test');
    assert.deepEqual(k.gruplar, ['ISG-Uzman']);
    await assert.rejects(akis(idp, { stateBoz: true }), /süresi doldu ya da tanınmadı/);
    // Giriş CSRF'i: geçerli ama başka tarayıcıda başlatılmış giriş (çerez yok ya da farklı) kabul edilmez
    for (const cerez of ['', null, 'baska-tarayicinin-state-degeri']) await assert.rejects(akis(idp, { cerez }), /bu tarayıcıda başlatılmadı/);
    idp.durum.kullanici.email_verified = false;
    await assert.rejects(akis(idp), /doğrulanmamış/);
    delete idp.durum.kullanici.email_verified;
    for (const [bozuk, ileti] of [['aud', /aud/], ['nonce', /nonce/], ['iss', /iss/], ['exp', /süresi dolmuş/]]) {
      idp.durum.bozuk = bozuk;
      await assert.rejects(akis(idp), ileti, bozuk);
    }
    idp.durum.bozuk = null;
    const yanlisSir = oidcOlustur({ issuer: idp.adres, istemci: idp.istemci, sir: 'yanlis-sir', donusUrl: 'http://127.0.0.1:1/donus' });
    const r = await fetch(await yanlisSir.baslat(), { redirect: 'manual' });
    const g = new URL(r.headers.get('location'));
    await assert.rejects(yanlisSir.tamamla({ code: g.searchParams.get('code'), state: g.searchParams.get('state') }, g.searchParams.get('state')), /jeton alınamadı/);
    // state tek kullanımlık
    const o = oidcOlustur({ issuer: idp.adres, istemci: idp.istemci, sir: idp.sir, donusUrl: 'http://127.0.0.1:1/donus' });
    const r2 = await fetch(await o.baslat(), { redirect: 'manual' });
    const g2 = new URL(r2.headers.get('location'));
    await o.tamamla({ code: g2.searchParams.get('code'), state: g2.searchParams.get('state') }, g2.searchParams.get('state'));
    await assert.rejects(o.tamamla({ code: g2.searchParams.get('code'), state: g2.searchParams.get('state') }, g2.searchParams.get('state')), /tanınmadı/);
  } finally { await idp.kapat(); }
});

test('yedek: çalışırken alınır, doğrulanır, geri yüklenir; eski yedekler temizlenir', async () => {
  const { mkdtempSync, writeFileSync, readdirSync, existsSync } = await import('node:fs');
  const { tmpdir } = await import('node:os');
  const { join } = await import('node:path');
  const { DatabaseSync } = await import('node:sqlite');
  const { al, dogrula, geriYukle } = await import('../node/yedek.mjs');
  const kok = mkdtempSync(join(tmpdir(), 'yedek-'));
  const yol = join(kok, 'uygulama.db');
  const canli = new DatabaseSync(yol);
  canli.exec("PRAGMA journal_mode = WAL; CREATE TABLE kayit (id INTEGER PRIMARY KEY, ad TEXT); INSERT INTO kayit (ad) VALUES ('bir'), ('iki')");
  const y = al(yol, join(kok, 'yedek')); // bağlantı açıkken (uygulama çalışıyor)
  assert.equal(dogrula(y).tablolar.kayit, 2);
  canli.exec("INSERT INTO kayit (ad) VALUES ('yedekten sonra')");
  canli.close();
  const onceki = geriYukle(y, yol);
  assert.ok(onceki && existsSync(onceki), 'önceki veri saklanır');
  const geri = new DatabaseSync(yol, { readOnly: true });
  assert.equal(geri.prepare('SELECT count(*) n FROM kayit').get().n, 2, 'yedek anındaki veri');
  geri.close();
  writeFileSync(join(kok, 'bozuk.db'), 'bu bir veritabanı değil');
  assert.throws(() => geriYukle(join(kok, 'bozuk.db'), yol));
  for (let i = 0; i < 3; i++) writeFileSync(join(kok, 'yedek', `uygulama-yedek-2020010${i}-0000.db`), '');
  al(yol, join(kok, 'yedek'), { sakla: 2 });
  assert.equal(readdirSync(join(kok, 'yedek')).length, 2);
});
