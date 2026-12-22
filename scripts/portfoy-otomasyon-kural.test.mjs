import { test } from 'node:test';
import assert from 'node:assert/strict';
import { tetikler, elleKalanYayin, mcpKaydi, dokumanDurumu, kitapcikDurumu, bekleyenler, siteEskime, rotaSurumFarki } from './portfoy-otomasyon-kural.mjs';

test('tetikler: blok ve tek satır biçimi', () => {
  assert.deepEqual(tetikler('name: x\non:\n  workflow_dispatch:\npermissions:\n  contents: write\n'), ['workflow_dispatch']);
  assert.deepEqual(tetikler('on:\n  push:\n    branches: [main]\n    paths: [DURUM.md]\n  workflow_dispatch:\njobs:\n'), ['push', 'workflow_dispatch']);
  assert.deepEqual(tetikler('on: { workflow_dispatch: {}, push: { branches: [main], paths: [DURUM.md] } }\n'), ['workflow_dispatch', 'push']);
});

test('yalnız elle çalışan yayın iş akışı bulgudur; diğer iş akışlarına bakılmaz (Kalkan kurulum kiti, 19 Aralık)', () => {
  assert.match(elleKalanYayin('kurulum-kiti.yml', 'on:\n  workflow_dispatch:\n'), /yalnız elle/);
  assert.equal(elleKalanYayin('kurulum-kiti.yml', 'on:\n  workflow_dispatch:\n  push:\n    paths: [DURUM.md]\n'), null);
  assert.equal(elleKalanYayin('kurum-paketi.yml', 'on:\n  workflow_dispatch:\n  schedule:\n    - cron: "1 1 * * 1"\n'), null);
  assert.equal(elleKalanYayin('yuk-testi.yml', 'on:\n  workflow_dispatch:\n'), null);
});

test('server.json olan depoda MCP kaydı server.json değişince çalışmalı (Emanet atlanmıştı)', () => {
  assert.equal(mcpKaydi(['package.json'], null), null);
  assert.match(mcpKaydi(['server.json'], null), /mcp-kayit.yml yok/);
  assert.match(mcpKaydi(['server.json'], 'on:\n  workflow_dispatch:\n'), /çalışmıyor/);
  assert.equal(mcpKaydi(['server.json'], 'on:\n  push:\n    branches: [main]\n    paths: [server.json]\n'), null);
});

test('proje dokümanı: yok, standart dışı ad, eskime eşikleri', () => {
  const simdi = Date.parse('2026-12-19T12:00:00Z');
  assert.equal(dokumanDurumu({ dosyalar: ['README.md'] }).seviye, 'yok');
  assert.equal(dokumanDurumu({ dosyalar: ['docs/PROJE_REHBERI.md'], dokumanTarihi: '2026-12-18T00:00:00Z', kodDegisen: 0, commitSayisi: 0, simdi }).seviye, 'ad');
  assert.equal(dokumanDurumu({ dosyalar: ['docs/PROJE.md'], dokumanTarihi: '2026-12-18T00:00:00Z', kodDegisen: 3, commitSayisi: 4, simdi }).seviye, 'tamam');
  assert.equal(dokumanDurumu({ dosyalar: ['docs/PROJE.md'], dokumanTarihi: '2026-12-18T00:00:00Z', kodDegisen: 3, commitSayisi: 12, simdi }).seviye, 'eski');
  assert.equal(dokumanDurumu({ dosyalar: ['docs/PROJE.md'], dokumanTarihi: '2026-11-30T00:00:00Z', kodDegisen: 1, commitSayisi: 2, simdi }).seviye, 'eski');
  assert.equal(dokumanDurumu({ dosyalar: ['docs/PROJE.md'], dokumanTarihi: '2026-11-30T00:00:00Z', kodDegisen: 0, commitSayisi: 20, simdi }).seviye, 'tamam', 'yalnız belge değiştiyse eski sayılmaz');
});

test('kitapçık: yok ya da dokümandan 7 günden fazla geride', () => {
  assert.equal(kitapcikDurumu(null, '2026-12-19T00:00:00Z'), 'kitapçık yok');
  assert.equal(kitapcikDurumu('2026-12-16T00:00:00Z', '2026-12-19T00:00:00Z'), null);
  assert.match(kitapcikDurumu('2026-12-01T00:00:00Z', '2026-12-19T00:00:00Z'), /gerisinde/);
});

test('bekleyen PR: eşik 3 gün, taslak sayılmaz, eskiden yeniye', () => {
  const simdi = Date.parse('2026-12-19T22:00:00Z');
  const p = (no, acildi, taslak = false) => ({ no, acildi, taslak });
  const b = bekleyenler([p(1, '2026-12-19T10:00:00Z'), p(2, '2026-12-15T19:00:00Z'), p(3, '2026-12-16T20:00:00Z'), p(4, '2026-12-10T00:00:00Z', true)], 3, simdi);
  assert.deepEqual(b.map((x) => x.no), [2, 3]);
});

test('sitedeki durum bilgisi: tarama 7, test günü 14 günden eskiyse bulgu; okunamayan tarih de bulgu', () => {
  const simdi = Date.parse('2026-12-22T06:00:00Z');
  assert.deepEqual(siteEskime({ sonTarama: '2026-12-15', testGunu: '2026-12-08', simdi }), []);
  assert.equal(siteEskime({ sonTarama: '2026-12-14', testGunu: '2026-12-07', simdi }).length, 2);
  assert.equal(siteEskime({ sonTarama: undefined, testGunu: undefined, simdi }).length, 2);
});

test('Rota notundaki sürüm: ara sürüm geride kalınca bulgu, yama farkı değil', () => {
  const d = (v) => `| Alan | Değer |\n|---|---|\n| **Sürüm** | ${v} |\n`;
  assert.match(rotaSurumFarki('Yayında (0.1.1); e-ticaret', d('0.6.1')), /0\.6\.1/);
  assert.equal(rotaSurumFarki('Yayında (0.6.1)', d('0.6.4')), null);
  assert.equal(rotaSurumFarki('Demo (3.14.0). Windows sürümü 3.12.0', d('3.14.0')), null);
  assert.equal(rotaSurumFarki('Yayında', d('0.6.1')), null);
  assert.equal(rotaSurumFarki('Yayında (0.6.1)', d('sürüm numarası yok')), null);
});
