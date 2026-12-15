#!/usr/bin/env node
// KOMUT_NOTLARI.md → "Sağlık adresleri" tablosunu koda karşı denetler (her PR'da, site kontrolünde).
// Hata defteri: "Kontrol komutunda yanlış adres verildi" (Pusula: /saglik yazıldı, adres /healthz'ydi).
//  1. Her satırdaki adresin yolu (ör. /healthz) Kaynak sütunundaki dosyada tırnak içinde geçer ('/healthz' ya da "/healthz").
//     Kaynak `depo/dosya` biçimindedir; dosya önce OGRENME_DEPOLAR klasöründen, yoksa GitHub'dan (main) okunur.
//  2. src/data/projects.ts'te `health` alanı olan her proje tabloda vardır ve yolu aynıdır.
// Kullanım: node tools/komut-notlari-kontrol.mjs [KOMUT_NOTLARI.md] [projects.ts]
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const KOK = process.cwd();
const notlar = process.argv[2] || join(KOK, 'docs/ogrenme/KOMUT_NOTLARI.md');
const projeler = process.argv[3] || join(KOK, 'src/data/projects.ts');

async function oku(depo, dosya) {
  if (depo === 'ysfdurak.com' && existsSync(join(KOK, dosya))) return readFileSync(join(KOK, dosya), 'utf8');
  const yerel = process.env.OGRENME_DEPOLAR && join(process.env.OGRENME_DEPOLAR, depo, dosya);
  if (yerel && existsSync(yerel)) return readFileSync(yerel, 'utf8');
  const r = await fetch(`https://raw.githubusercontent.com/ysfdurak/${depo}/main/${dosya}`).catch(() => null);
  return r && r.ok ? r.text() : null;
}

export function tabloSatirlari(md) {
  const bolum = md.split(/^## Sağlık adresleri/m)[1]?.split(/^## /m)[0] || '';
  return bolum.split('\n').filter(l => /^\|[^-]/.test(l) && /curl/.test(l)).map(l => {
    const h = l.split('|').map(x => x.trim());
    const adres = (h[2].match(/https:\/\/[^\s`]+/) || [])[0];
    const kaynak = (h[4] || '').replace(/`/g, '');
    return { proje: h[1], adres, kaynak };
  });
}

export function saglikliProjeler(ts) {
  // { slug, url, health } bloklarını kaba okur: aynı nesnede url ve health
  const sonuc = [];
  for (const parca of ts.split(/\n  \{\n|\n  \},?\n/)) {
    const url = parca.match(/^\s{4}url: '([^']+)'/m), health = parca.match(/^\s{4}health: '([^']+)'/m);
    if (url && health) sonuc.push({ url: url[1], health: health[1] });
  }
  return sonuc;
}

export async function denetle(md, ts, okuyucu = oku) {
  const hatalar = [];
  const satirlar = tabloSatirlari(md);
  if (!satirlar.length) return ['"Sağlık adresleri" tablosu bulunamadı'];
  for (const s of satirlar) {
    if (!s.adres) { hatalar.push(`${s.proje}: komutta https adresi yok`); continue; }
    const yol = new URL(s.adres).pathname;
    const m = s.kaynak.match(/^([^/]+)\/(.+)$/);
    if (!m) { hatalar.push(`${s.proje}: Kaynak sütunu "depo/dosya" değil`); continue; }
    const metin = await okuyucu(m[1], m[2]);
    if (metin == null) hatalar.push(`${s.proje}: kaynak okunamadı (${s.kaynak})`);
    else if (!metin.includes(`'${yol}'`) && !metin.includes(`"${yol}"`)) hatalar.push(`${s.proje}: ${yol} adresi ${s.kaynak} içinde yok`);
  }
  for (const p of saglikliProjeler(ts)) {
    const host = new URL(p.url).host;
    const s = satirlar.find(x => x.adres && new URL(x.adres).host === host);
    if (!s) hatalar.push(`${host}: projects.ts'te health var, tabloda satır yok`);
    else if (new URL(s.adres).pathname !== p.health) hatalar.push(`${host}: tabloda ${new URL(s.adres).pathname}, projects.ts'te ${p.health}`);
  }
  return hatalar;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const hatalar = await denetle(readFileSync(notlar, 'utf8'), readFileSync(projeler, 'utf8'));
  for (const h of hatalar) console.log('HATA', h);
  console.log(hatalar.length ? `Sağlık adresleri: ${hatalar.length} sorun` : 'Sağlık adresleri: tablo kodla uyumlu');
  process.exit(hatalar.length ? 1 : 0);
}
