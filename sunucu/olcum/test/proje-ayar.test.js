// Her ölçülen projenin panelde okunur ekran adı ya da hunisi olmalı (21 Aralık 2026, Video İş Etüdü).
// Video İş Etüdü kayıtta yalnız ad ve adresle duruyordu: sekmeler adresi değiştirmediği için "otomatik" ekran hep
// "ana" yazdı, uygulama işlem göndermedi; panelde 25 dakika kullanım ve "Henüz işlem yok" göründü, kimse fark etmedi.
// Bir kayıt ancak başka projenin kopyası ("kopya") ya da kendi ölçümü olan dış proje ("dis") ise bunlarsız kalabilir.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));

test('her ölçülen projede ekran adları ya da huni tanımlı', () => {
  const eksik = Object.entries(projeler)
    .filter(([k, v]) => !k.startsWith('_') && v && typeof v === 'object')
    .filter(([, v]) => !v.kopya && !v.dis && !v.site)
    .filter(([, v]) => !Object.keys(v.ekranlar ?? {}).length && !(v.huni ?? []).length)
    .map(([k]) => k);
  assert.deepEqual(eksik, [], `Panelde ne yapıldığı okunamaz: ${eksik.join(', ')} → projeler.json'a "ekranlar" ve "huni" ekle (uygulama ekran ve işlem göndermiyorsa önce onu bağla)`);
});
