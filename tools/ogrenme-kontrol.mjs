#!/usr/bin/env node
// Hâkimiyet Atölyesi soru bankalarını denetler.
// - biçim (kimlik, ünite, tür, üç ipucu, boşluk sorusunda cevap şıklarda)
// - her kaynak alıntısı belirtilen dosyada aynen geçiyor mu (doküman koddan koptu mu?)
// Kaynakta "depo" varsa dosya o depodan okunur: önce OGRENME_DEPOLAR klasöründe (yerel kopya),
// yoksa https://raw.githubusercontent.com/ysfdurak/<depo>/main/<dosya> adresinden.
// Kullanım: node tools/ogrenme-kontrol.mjs [banka.json ...]   (varsayılan: docs/ogrenme/*.json)
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const KOK = process.cwd();
const dosyalar = process.argv.slice(2).length
  ? process.argv.slice(2)
  : readdirSync(join(KOK, 'docs/ogrenme')).filter(f => f.endsWith('.json')).map(f => join('docs/ogrenme', f));
const TURLER = new Set(['yaz', 'bosluk', 'bozarak', 'senaryo', 'mulakatci']);
const onbellek = new Map();

async function oku(depo, dosya) {
  const anahtar = `${depo || ''}:${dosya}`;
  if (onbellek.has(anahtar)) return onbellek.get(anahtar);
  let metin = null;
  if (!depo) {
    if (existsSync(join(KOK, dosya))) metin = readFileSync(join(KOK, dosya), 'utf8');
  } else {
    const yerel = process.env.OGRENME_DEPOLAR && join(process.env.OGRENME_DEPOLAR, depo, dosya);
    if (yerel && existsSync(yerel)) metin = readFileSync(yerel, 'utf8');
    else {
      // Yüzlerce dosya okunuyor; tek bir ağ aksaması "kaynak yok" sayılmasın. 404 gerçek yokluktur, yeniden denenmez.
      for (let i = 0; i < 4 && metin === null; i++) {
        if (i) await new Promise(t => setTimeout(t, 1500 * i));
        const r = await fetch(`https://raw.githubusercontent.com/ysfdurak/${depo}/main/${dosya}`).catch(() => null);
        if (r?.ok) metin = await r.text();
        else if (r?.status === 404) break;
      }
    }
  }
  onbellek.set(anahtar, metin);
  return metin;
}

let toplamHata = 0;
for (const yol of dosyalar) {
  const banka = JSON.parse(readFileSync(join(KOK, yol), 'utf8'));
  const uniteler = new Set(banka.uniteler.map(u => u.id));
  const hatalar = [];
  const kimlikler = new Set();
  for (const s of banka.sorular) {
    const h = m => hatalar.push(`${s.id}: ${m}`);
    if (kimlikler.has(s.id)) h('kimlik tekrar ediyor');
    kimlikler.add(s.id);
    if (!uniteler.has(s.unite)) h(`bilinmeyen ünite ${s.unite}`);
    if (!TURLER.has(s.tur)) h(`bilinmeyen tür ${s.tur}`);
    if (!s.soru || !s.cevap) h('soru ya da cevap boş');
    if (!Array.isArray(s.anahtar) || !s.anahtar.length) h('anahtar nokta yok');
    if (!Array.isArray(s.ipuclari) || s.ipuclari.length !== 3) h('üç ipucu olmalı');
    if (s.tur === 'bosluk' && !(s.secenekler || []).includes(s.cevap)) h('boşluk cevabı şıklarda yok');
    if (!Array.isArray(s.kaynak) || !s.kaynak.length) h('kaynak yok');
    for (const k of s.kaynak || []) {
      const metin = await oku(k.depo, k.dosya);
      const ad = (k.depo ? k.depo + '/' : '') + k.dosya;
      if (metin === null) h(`kaynak dosyası okunamadı: ${ad}`);
      else if (!metin.includes(k.alinti)) h(`kaynak koptu: ${ad} içinde "${k.alinti}" bulunamadı`);
    }
  }
  for (const c of banka.ciftler || []) {
    const h = m => hatalar.push(`çift ${c.sol}: ${m}`);
    if (!c.proje || !c.sol || !c.sag || !c.kaynak) { h('proje, sol, sag ya da kaynak eksik'); continue; }
    const metin = await oku(c.kaynak.depo, c.kaynak.dosya);
    const ad = (c.kaynak.depo ? c.kaynak.depo + '/' : '') + c.kaynak.dosya;
    if (metin === null) h(`kaynak dosyası okunamadı: ${ad}`);
    else if (!metin.includes(c.kaynak.alinti)) h(`kaynak koptu: ${ad} içinde "${c.kaynak.alinti}" bulunamadı`);
  }
  if (banka.ciftler) console.log(`${banka.ad}: ${banka.ciftler.length} çift (${yol})`);
  const sayac = {};
  for (const s of banka.sorular) sayac[s.unite] = (sayac[s.unite] || 0) + 1;
  console.log(`${banka.ad}: ${banka.sorular.length} soru, ${uniteler.size} ünite (${yol})`);
  for (const u of banka.uniteler) console.log(`  ${u.id} ${u.ad}: ${sayac[u.id] || 0}`);
  if (hatalar.length) {
    console.error(`  ${hatalar.length} sorun:`);
    for (const m of hatalar) console.error('   - ' + m);
  }
  toplamHata += hatalar.length;
}
if (toplamHata) process.exit(1);
console.log('Tüm kaynak alıntıları yerinde.');
