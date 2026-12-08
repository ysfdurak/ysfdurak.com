import { test } from 'node:test';
import assert from 'node:assert/strict';
import { kalpYasi } from './kalp.mjs';

const simdi = Date.parse('2026-12-08T12:00:00Z');
const satir = (dkOnce) => `nobetci ${Math.round(simdi / 1000 - dkOnce * 60)} 2026-12-08T14:50:00+03:00\n`;

test('taze kalp atışı dakikayla okunur', () => assert.equal(kalpYasi(satir(7), simdi), 7));
test('eski kalp atışı sınırı aşar', () => assert.ok(kalpYasi(satir(45), simdi) > 30));
test('kalp atışı yoksa (Caddy varsayılan sayfası) okunamaz', () => assert.equal(kalpYasi('ysfdurak.com sunucusu çalışıyor', simdi), null));
