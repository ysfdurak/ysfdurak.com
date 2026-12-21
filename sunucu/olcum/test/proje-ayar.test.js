// Her ölçülen projenin panelde okunur ekran adı ya da hunisi olmalı (21 Aralık 2026, Video İş Etüdü).
// Video İş Etüdü kayıtta yalnız ad ve adresle duruyordu: sekmeler adresi değiştirmediği için "otomatik" ekran hep
// "ana" yazdı, uygulama işlem göndermedi; panelde 25 dakika kullanım ve "Henüz işlem yok" göründü, kimse fark etmedi.
// Bir kayıt ancak başka projenin kopyası ("kopya") ya da kendi ölçümü olan dış proje ("dis") ise bunlarsız kalabilir.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti } from '../src/depo.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));

test('her ölçülen projede ekran adları ya da huni tanımlı', () => {
  const eksik = Object.entries(projeler)
    .filter(([k, v]) => !k.startsWith('_') && v && typeof v === 'object')
    .filter(([, v]) => !v.kopya && !v.dis && !v.site)
    .filter(([, v]) => !Object.keys(v.ekranlar ?? {}).length && !(v.huni ?? []).length)
    .map(([k]) => k);
  assert.deepEqual(eksik, [], `Panelde ne yapıldığı okunamaz: ${eksik.join(', ')} → projeler.json'a "ekranlar" ve "huni" ekle (uygulama ekran ve işlem göndermiyorsa önce onu bağla)`);
});

// Diyalog (21 Aralık 2026): kayıtta "oturum" yazıyordu, gelen ad "ana_oturum" idi. Panel tanımsız ekranı işaretlemeli.

test('kayıtta adı olmayan ekran panel özetinde işaretlenir', async () => {
  const db = new PGlite();
  await kur(db);
  await db.query(`INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran) VALUES ('deneme','z','o','ekran','ana_oturum'), ('deneme','z','o','ekran','rapor')`);
  const s = await projeOzeti(db, 'deneme', 7, { ekranlar: { rapor: 'Rapor' } });
  const bul = (e) => s.ekranlar.find((x) => x.ekran === e);
  assert.equal(bul('ana_oturum').tanimsiz, true);
  assert.equal(bul('rapor').tanimsiz, false);
  await db.close();
});
