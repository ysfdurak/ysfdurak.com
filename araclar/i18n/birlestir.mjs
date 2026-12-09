#!/usr/bin/env node
// Vurguyla bölünmüş cümleleri tek iletide birleştirir.
//   __('Önce') + ' <b>' + __('Kaydet') + '</b> ' + __('düğmesine basın.')
//   → __('Önce {0}Kaydet{1} düğmesine basın.', ['<b>', '</b>'])
// Neden: parça parça çevrilen cümlede İngilizce söz dizimi kurulamaz ("ilk" + "tipe aittir").
// Katalogdaki karşılık parçaların çevirisinden kurulur; sonra elle gözden geçirilir.
// Kullanım: node araclar/i18n/birlestir.mjs <proje> [--dene]
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const acorn = require('acorn');
const walk = require('acorn-walk');
const MagicString = require('magic-string');

const KOK = path.resolve(process.argv[2] || '.');
const DENE = process.argv.includes('--dene');
const AYAR = JSON.parse(fs.readFileSync(path.join(KOK, 'i18n.json'), 'utf8'));
const KAT_YOL = path.join(KOK, AYAR.katalog);
const katMetin = fs.readFileSync(KAT_YOL, 'utf8');
const KATALOG = JSON.parse(katMetin.slice(katMetin.indexOf('{'), katMetin.lastIndexOf('}') + 1));

function globla(d) {
  const klasor = path.join(KOK, path.dirname(d)), dosya = path.basename(d);
  if (!fs.existsSync(klasor)) return [];
  const re = new RegExp('^' + dosya.replace(/[.+^$()|[\]\\]/g, '\\$&').replace(/\*/g, '[^/]*') + '$');
  return fs.readdirSync(klasor).filter((f) => re.test(f)).map((f) => path.join(klasor, f));
}

// Yalnız satır içi biçim etiketleri ve boşluk: cümleyi bölmez
const SATIR_ICI = /^(?:\s|<\/?(?:b|i|strong|em|code|kbd|u|mark|small)>)*$/;
const cagriMi = (n) => n.type === 'CallExpression' && n.callee.type === 'Identifier' && n.callee.name === '__'
  && n.arguments[0] && n.arguments[0].type === 'Literal' && typeof n.arguments[0].value === 'string'
  && (n.arguments.length === 1 || n.arguments[1].type === 'ArrayExpression');
const litMi = (n) => n.type === 'Literal' && typeof n.value === 'string';

function duz(n) { return n.type === 'BinaryExpression' && n.operator === '+' ? [...duz(n.left), ...duz(n.right)] : [n]; }

const tirnakla = (s) => "'" + s.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\n/g, '\\n').replace(/\u2028/g, '\\u2028') + "'";
// Mesajdaki {n} yer tutucularını kaydır (ICU sözdizimine dokunmadan)
const kaydir = (m, k) => m.replace(/\{(\d+)(?=[},])/g, (_, d) => '{' + (Number(d) + k));

let toplam = 0, eksik = [];
for (const d of AYAR.kaynaklar) for (const f of globla(d)) {
  const kod = fs.readFileSync(f, 'utf8');
  let ast; try { ast = acorn.parse(kod, { ecmaVersion: 'latest', sourceType: 'script', allowHashBang: true }); } catch { ast = acorn.parse(kod, { ecmaVersion: 'latest', sourceType: 'module' }); }
  const ms = new MagicString(kod);
  const goruldu = new Set();
  walk.ancestor(ast, {
    BinaryExpression(n, _s, ata) {
      if (n.operator !== '+' || goruldu.has(n)) return;
      const p = ata[ata.length - 2];
      if (p && p.type === 'BinaryExpression' && p.operator === '+') return;   // yalnız zincirin tepesi
      const og = duz(n);
      for (let i = 0; i < og.length; i++) {
        if (!cagriMi(og[i])) continue;
        // __ (lit-satır-içi __)+ dizisi
        let j = i, dizi = [og[i]];
        while (j + 2 < og.length && litMi(og[j + 1]) && SATIR_ICI.test(og[j + 1].value) && cagriMi(og[j + 2])) { dizi.push(og[j + 1], og[j + 2]); j += 2; }
        if (dizi.length < 3) continue;
        // Bölen literallerin hiçbiri etiket içermiyorsa (yalnız boşluk) birleştirme yapma: ayrı cümleler olabilir
        if (!dizi.some((x) => litMi(x) && /</.test(x.value))) { i = j; continue; }
        // Zincirden önceki literalin sonundaki açılış etiketi ('<p><b>') ve sonrakinin başındaki kapanış ('</b> · ') da cümleye girer
        const once = og[i - 1] && litMi(og[i - 1]) ? /((?:<(?:b|i|strong|em|code|kbd|u|mark|small)>)+)$/.exec(og[i - 1].value) : null;
        const sonra = og[j + 1] && litMi(og[j + 1]) ? /^((?:<\/(?:b|i|strong|em|code|kbd|u|mark|small)>)+)/.exec(og[j + 1].value) : null;
        let msg = '', en = '', args = [], ok = true;
        if (once) { const k = args.length; args.push(tirnakla(once[1])); msg += '{' + k + '}'; en += '{' + k + '}'; }
        for (const x of dizi) {
          if (litMi(x)) {
            // baştaki/sondaki boşluk mesajda kalır; etiketler yer tutucu olur
            const parca = x.value.split(/(<\/?[a-z]+>)/);
            for (const q of parca) {
              if (!q) continue;
              if (q.startsWith('<')) { const k = args.length; args.push(tirnakla(q)); msg += '{' + k + '}'; en += '{' + k + '}'; }
              else { msg += q; en += q; }
            }
          } else {
            const m = x.arguments[0].value, ek = x.arguments[1] ? x.arguments[1].elements.map((e) => ms.original.slice(e.start, e.end)) : [];
            const k = args.length;
            msg += kaydir(m, k);
            const c = KATALOG[m];
            if (c === undefined) ok = false; else en += kaydir(c, k);
            args.push(...ek);
          }
        }
        if (sonra) { const k = args.length; args.push(tirnakla(sonra[1])); msg += '{' + k + '}'; en += '{' + k + '}'; }
        msg = msg.replace(/\s+/g, ' '); en = en.replace(/\s+/g, ' ');
        // Baştaki ve sondaki boşluk iletinin dışında kalır
        const bosBas = /^\s*/.exec(msg)[0], bosSon = /\s*$/.exec(msg)[0];
        msg = msg.trim(); en = en.trim();
        const bas = dizi[0].start, son = dizi[dizi.length - 1].end;
        let yeni = '__(' + tirnakla(msg) + ', [' + args.join(', ') + '])';
        if (bosBas) yeni = tirnakla(bosBas) + ' + ' + yeni;
        if (bosSon) yeni += ' + ' + tirnakla(bosSon);
        ms.overwrite(bas, son, yeni);
        // Komşu literallerden alınan etiketleri kaldır (literal boşalırsa '' kalır, zararsız)
        const kes = (lit, yeniDeger) => ms.overwrite(lit.start, lit.end, tirnakla(yeniDeger));
        if (once) kes(og[i - 1], og[i - 1].value.slice(0, -once[1].length));
        if (sonra) kes(og[j + 1], og[j + 1].value.slice(sonra[1].length));
        if (ok) KATALOG[msg] = en; else eksik.push(msg);
        toplam++; i = j;
      }
    },
  });
  if (ms.hasChanged() && !DENE) fs.writeFileSync(f, ms.toString());
}
if (!DENE) {
  const sirali = Object.fromEntries(Object.entries(KATALOG).sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0)));
  fs.writeFileSync(KAT_YOL, katMetin.slice(0, katMetin.indexOf('{')) + JSON.stringify(sirali, null, 1) + ';\n');
}
console.log('birleştirilen cümle ' + toplam + (eksik.length ? ' · karşılığı kurulamayan ' + eksik.length + ':\n  ' + eksik.join('\n  ') : '') + (DENE ? ' · DENEME' : ''));
