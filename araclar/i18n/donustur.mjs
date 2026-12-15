#!/usr/bin/env node
// Tek seferlik geçiş aracı (Aralık 2026): bir projedeki arayüz metinlerini __() çağrılarına dönüştürür.
//   node araclar/i18n/donustur.mjs <proje-klasörü> [--dene]
// Proje ayarı <proje>/i18n.json:
//   { "kaynaklar": ["src/ui/*.js"], "html": ["index.html"], "dokunma": [...], "dokunma_desen": [...],
//     "katalog": "src/i18n/i18n-en.js", "eski_sozluk": "src/i18n/ceviri-en.js", "eski_cevirmen": "src/i18n/ceviri.js" }
// Ne yapar:
//   1. JS'de '+' ile birleşen ya da şablon dizesindeki metni TEK iletiye çevirir: 'Toplam ' + n + ' adres' → __('Toplam {0} adres', [n]).
//      HTML kuran dizelerde etiketler kalır, yalnız etiket arasındaki metin ve title/placeholder/aria-label/alt çevrilir.
//   2. Statik HTML'de metne data-i18n, niteliklere data-i18n-attr ekler.
//   3. İngilizce katalogu eski sözlükten (çalışma zamanı çevirmeniyle) üretir; çevrilemeyenleri listeler; çoğulları ICU'ya çevirir.
// Kod dönüşümü acorn ile ayrıştırılır, magic-string ile yalnız ilgili aralıklar yeniden yazılır (biçim korunur).
import fs from 'node:fs';
import path from 'node:path';
import * as acorn from 'acorn';
import * as walk from 'acorn-walk';
import MagicString from 'magic-string';

const KOK = path.resolve(process.argv[2] || '.');
const DENE = process.argv.includes('--dene');
const AYAR = JSON.parse(fs.readFileSync(path.join(KOK, 'i18n.json'), 'utf8'));

// ---------- arayüz metni sezgisi (ceviri_kontrol.py arayuz_metni ile aynı) ----------
const TR = /[çğıöşüÇĞİÖŞÜ]/, HARF = /[A-Za-zÇĞİÖŞÜçğıöşü]/;
const KOD = /=>|;(?! |$)|[{}]|^[.#[]|^\/|:\/\/|^\w+\(|\$\{|^--|^[a-z]+[A-Z]\w*$|\.(js|css|json|html|png|svg|py|csv)$|^[\w-]+:\{\d+\}|\w\/\{\d+\}|\$\{\d+\}\$/;
const SINIF = /^[a-z0-9{}_]+(?:-[a-z0-9{}_-]+)?(?: [a-z0-9{}_]+(?:-[a-z0-9{}_-]+)?)*$/;
const SQL = /\b(CREATE|SELECT|INSERT|UPDATE|DELETE FROM|NOT NULL|INTEGER|PRIMARY KEY|PRAGMA|ORDER BY|GROUP BY|LEFT JOIN)\b|^\s*(AND|OR|WHERE) [\w.]+ ?(=|<|>|IN\b|IS\b|LIKE\b)/;
function globla(desen) {
  const parca = desen.split('/'), dosya = parca.pop(), klasor = path.join(KOK, ...parca);
  if (!fs.existsSync(klasor)) return [];
  const re = new RegExp('^' + dosya.replace(/[.+^$()|[\]\\]/g, '\\$&').replace(/\*/g, '[^/]*') + '$');
  return fs.readdirSync(klasor).filter((f) => re.test(f)).map((f) => path.join(klasor, f));
}
const SINIFLAR = new Set();
for (const d of (AYAR.css || [])) for (const f of globla(d)) for (const m of fs.readFileSync(f, 'utf8').matchAll(/\.([a-zA-Z][\w-]*)/g)) SINIFLAR.add(m[1]);
const DOKUNMA = new Set(AYAR.dokunma || []), DOKUNMA_D = (AYAR.dokunma_desen || []).map((d) => new RegExp(d));
export function arayuzMetni(s) {
  // Bütün kelimeleri CSS sınıfı olan dize sınıf listesidir; 'risk-{0}' gibi önek + yer tutucu da (risk-yuksek sınıfı varsa)
  const sinifMi = (k) => SINIFLAR.has(k) || (/^[\w-]+-\{\d+\}$/.test(k) && [...SINIFLAR].some((c) => c.startsWith(k.replace(/\{\d+\}$/, ''))));
  if (SINIFLAR.size && s.split(/\s+/).filter((k) => k && !/^\{\d+\}$/.test(k)).every(sinifMi)) return false;
  if (!s || !HARF.test(s) || s.length < 2) return false;
  if (/^[MmLlHhVvCcQqAaZz]\s?(\{\d+\}|-?\d)/.test(s) && !/[a-z]{3,}/.test(s)) return false;   // SVG yolu
  // Boşluksuz, Türkçe harfsiz ve /, ?, =, & içeren: adres ya da sorgu ('kartlar?{0}', 'yer={0}')
  if (!TR.test(s) && !s.includes(' ') && /[/?=&]/.test(s.replace(/\{\d+\}/g, ''))) return false;
  // Yer tutucular çıkınca üç harfli bir kelime kalmıyorsa ek ya da kod parçasıdır ('{0}nd{1}n')
  if (/\{\d+\}/.test(s) && !TR.test(s) && !/[A-Za-z]{3,}/.test(s.replace(/\{\d+\}/g, ' '))) return false;
  if (DOKUNMA.has(s) || DOKUNMA_D.some((r) => r.test(s))) return false;
  if (SQL.test(s)) return false;
  // Türkçe harfli ve en az üç kelimelik metin koddan gelmez: ";" ya da "." ile başlasa da arayüz metnidir
  if (TR.test(s) && (s.match(/[A-Za-zÇĞİÖŞÜçğıöşü]{2,}/g) || []).length >= 3) return true;
  if (!s.includes(' ') && /[/:$]/.test(s) && !TR.test(s)) return false;   // yol, anahtar: api/{0} ("Başlangıç/bitiş", "Amaç:" metindir)
  if (KOD.test(s.replace(/\{\d+\}/g, '0'))) return false;
  if (/^(?:Türkçe|English)(?: \(beta\))?$/.test(s)) return false;
  if ((SINIF.test(s) && !TR.test(s) && !s.replace(/^[{}0-9]+|[{}0-9]+$/g, '').includes(' ')) || (SINIF.test(s) && s.includes('-')) || SQL.test(s) || s === 'use strict') return false;
  if (TR.test(s)) return true;
  if (/\{\d+\}/.test(s) && /(?:^|[\s·])[a-z]{3,}\b/.test(s)) return true;
  if ((s.match(/[A-Za-z]+/g) || []).length >= 2 && /[A-Za-z] [A-Za-z]/.test(s)) return true;
  if (/[A-Za-z]*[a-z]{2,} ?[/—–(] ?[A-Za-z]*[a-z]{2,}/.test(s) && s.includes(' ') && !/^[a-z]+\/[\w.+-]+;/.test(s) && !s.startsWith(';')) return true;
  if (/^[^\wçğıöşüÇĞİÖŞÜ\s;]?\s?[A-Z][a-z]{2,}(?:…|:)?$/.test(s)) return true;
  return /^[A-Z][a-z]{2,}$/.test(s);
}

// İki etiket arasındaki kısa metin ('<th>Ad</th>', '<b>Kat:</b>', '<span>tur</span>'): kısaltma (SKU, R²) ve birim (kg, m, L) değilse arayüz metnidir
export function hucreMetni(t) {
  if (!/^[A-Za-zÇĞİÖŞÜçğıöşü][A-Za-zÇĞİÖŞÜçğıöşü .,:*()/-]*$/.test(t) || !/[A-Za-zÇĞİÖŞÜçğıöşü]{2,}/.test(t)) return false;
  if (DOKUNMA.has(t) || DOKUNMA_D.some((r) => r.test(t))) return false;
  if (/^[A-Z0-9 .:*()/-]+$/.test(t)) return false;                       // SKU, ABC, R/K
  if (/^[\w.-]+$/.test(t) && /[.-]\w/.test(t)) return false;                 // dosya adı, kod: wdl.html, wdl-plan-bundle
  if (/^(?:kg|g|m|cm|mm|km|L|ml|px|sn|dk|sa|m²|m³)\b[ .:*]*$/.test(t)) return false;
  return true;
}

// ---------- dışarıda tutulan bağlamlar ----------
const HARIC_YONTEM = new Set(['querySelector', 'querySelectorAll', 'getElementById', 'getElementsByClassName', 'getAttribute', 'hasAttribute', 'removeAttribute',
  'addEventListener', 'removeEventListener', 'indexOf', 'lastIndexOf', 'includes', 'startsWith', 'endsWith', 'split', 'replace', 'replaceAll', 'match', 'matchAll',
  'test', 'exec', 'closest', 'matches', 'getItem', 'setItem', 'removeItem', 'require', 'localeCompare', 'createElement', 'getContext', 'postMessage',
  'getSetting', 'setSetting', 'toLocaleString', 'toLocaleDateString', 'importScripts', 'fetch', 'log', 'warn', 'debug', 'info', 'error', 'time', 'timeEnd',
  '__', '__a', '__c', '__n', '__v', '__d', 'gonder', 'T', 'cev', 'RegExp', 'Symbol', 'define', 'toggle', 'contains', 'add', 'remove']);
const KARSILASTIR = new Set(['===', '!==', '==', '!=', 'in', 'instanceof', '<', '>', '<=', '>=']);

function haricMi(node, ata) {
  const p = ata[ata.length - 2];
  if (!p) return false;
  if (p.type === 'Property' && p.key === node && !p.computed) return true;
  // Öznitelik nesnesinde kod değerleri: { class: 'rozet risk-' + r, id: …, href: …, type: … }
  const KOD_OZELLIK = new Set(['class', 'className', 'id', 'href', 'src', 'type', 'role', 'for', 'htmlFor', 'name', 'style', 'rel', 'target', 'method', 'action', 'lang', 'dir', 'value']);
  if (p.type === 'Property' && p.value === node && !p.computed && KOD_OZELLIK.has(p.key.name || p.key.value)) return true;
  if (p.type === 'MemberExpression' && p.property === node) return true;
  if (p.type === 'SwitchCase' && p.test === node) return true;
  if (p.type === 'BinaryExpression' && KARSILASTIR.has(p.operator)) return true;
  if (p.type === 'ImportDeclaration' || p.type === 'ExportNamedDeclaration') return true;
  if (p.type === 'ExpressionStatement' && p.directive) return true;
  if (p.type === 'TaggedTemplateExpression') return true;
  // Form değeri veridir (sel.value = 'Sevkiyat'): çevrilirse sunucuya İngilizce gider
  if (p.type === 'AssignmentExpression' && p.right === node && p.left.type === 'MemberExpression' && !p.left.computed && p.left.property.name === 'value') return true;
  if ((p.type === 'CallExpression' || p.type === 'NewExpression') && p.arguments.includes(node)) {
    const c = p.callee, ad = c.type === 'Identifier' ? c.name : c.type === 'MemberExpression' && !c.computed ? c.property.name : '';
    // Genel adlar (add, remove, test…) yalnız yöntem çağrısında dışarıda: yerel add(sev, code, ids, msg) metin alır
    const yalinIzinli = new Set(['log', 'gonder', 'require', '__', '__a', '__c', '__n', '__v', '__d', 'T', 'cev', 'RegExp', 'Symbol', 'define', 'fetch', 'importScripts', 'getComputedStyle']);
    // Projeye özel: i18n.json "haric_cagri" (ör. api('cagri/' + id) — ilk argüman adrestir)
    if ((AYAR.haric_cagri || []).includes(ad) && p.arguments[0] === node) return true;
    if (HARIC_YONTEM.has(ad) && (c.type === 'MemberExpression' || yalinIzinli.has(ad))) {
      // setAttribute('title', 'Metin') ikinci argüman metindir; replace(..., 'metin') ikinci argüman metin olabilir
      if (ad === 'setAttribute' && p.arguments.indexOf(node) === 1) return false;
      return true;
    }
    if (ad === 'setAttribute' && p.arguments.indexOf(node) === 0) return true;
    // console.* ve Error dışı her çağrı argümanı metin olabilir
  }
  // console.log('...') gibi: herhangi bir atası console çağrısıysa
  for (let i = ata.length - 2; i >= 0; i--) {
    const a = ata[i];
    if (a.type === 'CallExpression' && a.callee.type === 'MemberExpression' && a.callee.object.type === 'Identifier' && a.callee.object.name === 'console') return true;
  }
  return false;
}

// ---------- birleştirme zincirini düzleştir ----------
function dizeMi(n) { return n.type === 'Literal' && typeof n.value === 'string'; }
function duz(n) {
  if (n.type === 'BinaryExpression' && n.operator === '+') {
    const sol = duz(n.left);
    // Baştaki iki sayının toplamı ('a + b + " adet"') tek ifade kalır: yer tutucuya bölünürse toplama birleştirmeye döner
    const solDize = sol.some((t) => t.k === 'lit');
    const solT = solDize || sol.length === 1 ? sol : [{ k: 'expr', n: n.left }];
    const sag = n.right.type === 'BinaryExpression' && n.right.operator === '+' ? [{ k: 'expr', n: n.right }] : duz(n.right);
    return solT.concat(sag);
  }
  if (dizeMi(n)) return [{ k: 'lit', s: n.value }];
  if (n.type === 'TemplateLiteral') {
    const out = [];
    n.quasis.forEach((q, i) => { if (q.value.cooked) out.push({ k: 'lit', s: q.value.cooked }); if (n.expressions[i]) out.push({ k: 'expr', n: n.expressions[i] }); });
    return out;
  }
  return [{ k: 'expr', n }];
}

// ---------- jeton akışı → çıktı öğeleri (etiket / metin koşusu / nitelik) ----------
const NITELIK = new Set(['title', 'placeholder', 'aria-label', 'alt']);
function ogeler(jetonlar) {
  // durum: metin | etiket; etiket içinde title/placeholder/aria-label/alt değeri parça parça (metin + ifade) toplanır
  const out = []; let kosu = [], kosuBas = false, durum = 'metin', etiket = '', tirnak = null, nitelikAd = '', vp = null;
  // arada: koşu iki etiketin arasında ('<th>Ad</th>'): tek kelime de olsa hücre/etiket metnidir
  const kosuBitir = (kapanis) => { if (kosu.length) out.push({ k: 'kosu', p: kosu, arada: kosuBas && !!kapanis }); kosu = []; kosuBas = false; };
  const etiketBosalt = () => { if (etiket) out.push({ k: 'lit', s: etiket }); etiket = ''; };
  const ekle = (dizi, c) => { if (dizi.length && dizi[dizi.length - 1].k === 'txt') dizi[dizi.length - 1].s += c; else dizi.push({ k: 'txt', s: c }); };
  for (const j of jetonlar) {
    if (j.k === 'expr') {
      if (durum === 'metin') kosu.push(j);
      else if (vp) vp.push(j);
      else { etiketBosalt(); out.push(j); }
      continue;
    }
    const s = j.s;
    for (let i = 0; i < s.length; i++) {
      const c = s[i];
      if (durum === 'metin') {
        if (c === '<' && /[a-zA-Z/!]/.test(s[i + 1] || '')) { kosuBitir(true); durum = 'etiket'; etiket = c; tirnak = null; continue; }
        ekle(kosu, c); continue;
      }
      if (tirnak) {
        if (c !== tirnak) { if (vp) ekle(vp, c); else etiket += c; continue; }
        if (vp) {
          const metin = vp.map((q) => q.k === 'txt' ? q.s : '{0}').join('').trim();
          if (metin && !/^\{0\}$/.test(metin) && arayuzMetni(metin.replace(/\{0\}/g, '{0}'))) { etiketBosalt(); out.push({ k: 'nitelik', p: vp }); }
          else { etiketBosalt(); vp.forEach((q) => out.push(q.k === 'txt' ? { k: 'lit', s: q.s } : q)); }
          vp = null;
        }
        etiket += c; tirnak = null; continue;
      }
      if (c === '"' || c === "'") {
        tirnak = c; etiket += c;
        const m = /([\w-]+)\s*=\s*["']$/.exec(etiket); nitelikAd = m ? m[1].toLowerCase() : '';
        vp = NITELIK.has(nitelikAd) ? [] : null; continue;
      }
      etiket += c;
      if (c === '>') { etiketBosalt(); durum = 'metin'; kosuBas = true; }
    }
  }
  if (vp) { etiketBosalt(); vp.forEach((q) => out.push(q.k === 'txt' ? { k: 'lit', s: q.s } : q)); }
  if (durum === 'etiket') etiketBosalt();
  kosuBitir();
  return out;
}

function tirnakla(s) { return "'" + s.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\n/g, '\\n').replace(/\r/g, '\\r').replace(/\u2028/g, '\\u2028') + "'"; }
const BASIT = new Set(['Identifier', 'MemberExpression', 'CallExpression', 'Literal', 'ThisExpression', 'TemplateLiteral', 'ArrayExpression', 'NewExpression']);

const iletiler = new Map();   // msgid → [dosya]
const modulRapor = [];       // sunucu dosyasında modül düzeyinde değişkenli metin (elle ele alınır)
let degisen = 0;

function dosyaDonustur(dosya) {
  const kaynak = fs.readFileSync(dosya, 'utf8');
  let ast;
  try { ast = acorn.parse(kaynak, { ecmaVersion: 'latest', sourceType: 'script', allowHashBang: true, allowReturnOutsideFunction: true }); }
  catch (e) { ast = acorn.parse(kaynak, { ecmaVersion: 'latest', sourceType: 'module', allowHashBang: true }); }
  const ms = new MagicString(kaynak), adaylar = [];
  walk.fullAncestor(ast, (node, _s, ata) => {
    const p = ata[ata.length - 2];
    const zincir = node.type === 'BinaryExpression' && node.operator === '+';
    const dize = dizeMi(node) || node.type === 'TemplateLiteral';
    if (!zincir && !dize) return;
    // zincirin içindeki parça kökün parçasıdır (sol çocuk ya da doğrudan işlenen)
    if (p && p.type === 'BinaryExpression' && p.operator === '+' && (p.left === node || dize)) return;
    if (zincir && !duz(node).some((t) => t.k === 'lit')) return;
    if (haricMi(node, ata)) return;
    adaylar.push(node);
  });
  // Sunucu dosyası (i18n.json "sunucu_kaynaklar"): modül düzeyindeki metin başlangıçta bir kez hesaplanır, o an istek
  // dili yoktur. Değişkensiz olan __n() ile işaretlenir (gettext N_: metni değiştirmez, katalogda yer alır; gösterimde
  // __d()/__v() ya da __() argümanı olarak çevrilir). Değişkenli olan rapor edilir.
  const sunucu = (AYAR.sunucu_kaynaklar || []).some((d) => globla(d).includes(dosya));
  const islevde = new Set();
  if (sunucu) walk.fullAncestor(ast, (node, _s, ata) => { if (ata.slice(0, -1).some((a) => /Function/.test(a.type))) islevde.add(node); });
  adaylar.sort((a, b) => (a.end - a.start) - (b.end - b.start));
  const dosyaIleti = [];
  for (const n of adaylar) {
    const og = ogeler(duz(n));
    let ceviri = false;
    const parca = [];
    for (const o of og) {
      if (o.k === 'lit') { parca.push({ k: 'lit', s: o.s }); continue; }
      if (o.k === 'expr') { parca.push({ k: 'expr', n: o.n }); continue; }
      if (o.k === 'nitelik') {
        let m = '', args = [];
        for (const q of o.p) { if (q.k === 'txt') m += q.s; else { m += '{' + args.length + '}'; args.push(q.n); } }
        const t = m.trim(), bas = m.slice(0, m.indexOf(t)), son = m.slice(m.indexOf(t) + t.length);
        parca.push({ k: 'lit', s: bas }); parca.push({ k: 'cagri', ad: '__a', msg: t, args }); parca.push({ k: 'lit', s: son });
        dosyaIleti.push(t); ceviri = true; continue;
      }
      // metin koşusu
      let msg = '', args = [];
      for (const q of o.p) { if (q.k === 'txt') msg += q.s.replace(/\{/g, '{{').replace(/\}/g, '}}'); else { msg += '{' + args.length + '}'; args.push(q.n); } }
      const yalin = msg.replace(/\{\{/g, '{').replace(/\}\}/g, '}');
      const t = yalin.trim();
      // Etiket ortasında başlayan parça ('" style="…" title="') ve CSS yazı tipi ('bold {0}px …') metin değildir
      const kodParcasi = /[\w-]+="|="|\{\d+\}px|\dpx\b|^bold |^italic /.test(t);
      // Türkçe kısa birimler ("{0} sn", "{0} dk", "TL/sa", "{0} adet") Türkçe harfsizdir ama arayüz metnidir
      const birim = /(?:^|[\s\d}/(])(?:sn|dk|sa|adet|gün)(?:$|[\s/).,·])/.test(t) && /\{\d+\}|\d/.test(t);
      const hucre = o.arada && hucreMetni(t);
      if (!TR.test(t) && !t.includes(' ') && /[/?=&]/.test(t)) { for (const q of o.p) parca.push(q.k === 'txt' ? { k: 'lit', s: q.s } : { k: 'expr', n: q.n }); continue; }
      // Yer tutucular çıkınca 3 harfli kelime kalmayan parça ek ya da koddur ('{0}nd{1}n'); hücre metni ayrı kural
      if (!hucre && !birim && !TR.test(t) && !/[A-Za-z]{3,}/.test(t.replace(/\{\d+\}/g, ' '))) { for (const q of o.p) parca.push(q.k === 'txt' ? { k: 'lit', s: q.s } : { k: 'expr', n: q.n }); continue; }
      if (!t || kodParcasi || !/[A-Za-zÇĞİÖŞÜçğıöşü]/.test(t.replace(/\{\d+\}/g, '')) || !(birim || hucre || arayuzMetni(t) || arayuzMetni(t.replace(/\{\d+\}/g, ' ').replace(/\s+/g, ' ').trim())) || /\{\{|\}\}/.test(msg)) {
        for (const q of o.p) parca.push(q.k === 'txt' ? { k: 'lit', s: q.s } : { k: 'expr', n: q.n });
        continue;
      }
      const bas = yalin.slice(0, yalin.indexOf(t)), son = yalin.slice(yalin.indexOf(t) + t.length);
      if (sunucu && !islevde.has(n)) {
        if (args.length) { modulRapor.push(path.relative(KOK, dosya) + ': ' + t.slice(0, 70)); for (const q of o.p) parca.push(q.k === 'txt' ? { k: 'lit', s: q.s } : { k: 'expr', n: q.n }); continue; }
        parca.push({ k: 'lit', s: bas }); parca.push({ k: 'cagri', ad: '__n', msg: t, args }); parca.push({ k: 'lit', s: son });
      } else { parca.push({ k: 'lit', s: bas }); parca.push({ k: 'cagri', ad: '__', msg: t, args }); parca.push({ k: 'lit', s: son }); }
      dosyaIleti.push(t); ceviri = true;
    }
    if (!ceviri) continue;
    // çıktı
    const kod = [];
    for (const q of parca) {
      if (q.k === 'lit') { if (!q.s) continue; if (kod.length && kod[kod.length - 1].lit !== undefined) kod[kod.length - 1].lit += q.s; else kod.push({ lit: q.s }); }
      else if (q.k === 'expr') { const s = ms.slice(q.n.start, q.n.end); kod.push({ src: BASIT.has(q.n.type) ? s : '(' + s + ')' }); }
      else kod.push({ src: q.ad + '(' + tirnakla(q.msg) + (q.args.length ? ', [' + q.args.map((a) => ms.slice(a.start, a.end)).join(', ') + ']' : '') + ')' });
    }
    let yeni = kod.map((k) => k.lit !== undefined ? tirnakla(k.lit) : k.src).join(' + ');
    if (kod.length > 1 && !(n.type === 'BinaryExpression')) yeni = '(' + yeni + ')';
    // İlk iki öğe ifade ise ('a' yok) sayı toplaması olmasın: başa boş dize
    if (kod.length > 1 && kod[0].lit === undefined && kod[1].lit === undefined) yeni = (n.type === 'BinaryExpression' ? "'' + " : "('' + ") + yeni.replace(/^\(/, '');
    // Önündeki karakter bir tanımlayıcıya aitse (return'Metin' → return__('Metin')) araya boşluk girer; yoksa iki
    // sözcük birleşip yeni bir ad olur ve sayfa ReferenceError verir (Kıvılcım, 15 Aralık 2026).
    if (n.start > 0 && /[\w$]/.test(kaynak[n.start - 1]) && /^[\w$(]/.test(yeni)) yeni = ' ' + yeni;
    ms.overwrite(n.start, n.end, yeni);
    degisen++;
  }
  dosyaIleti.forEach((m) => { if (!iletiler.has(m)) iletiler.set(m, new Set()); iletiler.get(m).add(path.relative(KOK, dosya)); });
  if (!DENE && dosyaIleti.length) fs.writeFileSync(dosya, ms.toString());
  return dosyaIleti.length;
}

// ---------- statik HTML ----------
function htmlDonustur(dosya) {
  let h = fs.readFileSync(dosya, 'utf8');
  const jeton = [...h.matchAll(/<!--[\s\S]*?-->|<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>|<title>[\s\S]*?<\/title>|<[^>]+>|[^<]+/g)].map((m) => ({ s: m[0], i: m.index }));
  let say = 0;
  const yeni = jeton.map((j, k) => {
    let s = j.s;
    if (/^<title>/.test(s)) { const t = s.replace(/<\/?title>/g, '').trim(); if (arayuzMetni(t)) { iletiEkle(t, dosya); say++; } return s; }
    if (/^<[a-zA-Z]/.test(s) && !/^<(script|style)/i.test(s)) {
      if (/\sdata-i18n-attr=/.test(s)) return s;   // ikinci çalıştırma: zaten işaretli
      const nit = [];
      for (const m of s.matchAll(/\s(title|placeholder|aria-label|alt)="([^"]+)"/g)) if (arayuzMetni(m[2].trim())) { nit.push(m[1]); iletiEkle(m[2].trim(), dosya); }
      if (nit.length) { s = s.replace(/^<([a-zA-Z][\w-]*)/, '<$1 data-i18n-attr="' + nit.join(' ') + '"'); say++; }
      return s;
    }
    if (s.startsWith('<')) return s;
    const t = s.replace(/\s+/g, ' ').trim();
    if (jeton[k - 1] && /\sdata-i18n[\s>]/.test(jeton[k - 1].s)) return s;   // zaten işaretli öğenin metni
    if (!t || !arayuzMetni(t)) return s;
    iletiEkle(t, dosya); say++;
    const onceki = jeton[k - 1], sonraki = jeton[k + 1];
    const ad = onceki && /^<([a-zA-Z][\w-]*)/.exec(onceki.s);
    if (ad && sonraki && new RegExp('^</' + ad[1] + '>', 'i').test(sonraki.s)) { yeniOnceki.set(k - 1, true); return s; }
    const b = s.slice(0, s.indexOf(s.trim())), son = s.slice(s.indexOf(s.trim()) + s.trim().length);
    return b + '<span data-i18n>' + s.trim() + '</span>' + son;
  });
  // tek metin çocuğu olan öğeye data-i18n
  for (const k of yeniOnceki.keys()) yeni[k] = yeni[k].replace(/^<([a-zA-Z][\w-]*)/, '<$1 data-i18n');
  yeniOnceki.clear();
  if (!DENE && say) fs.writeFileSync(dosya, yeni.join(''));
  return say;
}
const yeniOnceki = new Map();
function iletiEkle(m, dosya) { if (!iletiler.has(m)) iletiler.set(m, new Set()); iletiler.get(m).add(path.relative(KOK, dosya)); }

// ---------- çalıştır ----------
let toplam = 0;
for (const d of AYAR.kaynaklar) for (const f of globla(d)) { const n = dosyaDonustur(f); toplam += n; if (n) console.log('  ' + path.relative(KOK, f) + ': ' + n); }
for (const d of AYAR.html || []) for (const f of globla(d)) { const n = htmlDonustur(f); if (n) console.log('  ' + path.relative(KOK, f) + ' (HTML): ' + n); }

// İngilizce çoğul: "{0} errors" → ICU (sayı 1 ise tekil)
const ADLAR = { errors: 'error', warnings: 'warning', locations: 'location', aisles: 'aisle', racks: 'rack', tours: 'tour', stops: 'stop', lines: 'line',
  orders: 'order', units: 'unit', moves: 'move', days: 'day', pallets: 'pallet', carriers: 'carrier', SKUs: 'SKU', objects: 'object', people: 'person',
  pickers: 'picker', vehicles: 'vehicle', experiments: 'experiment', parameters: 'parameter', codes: 'code', rows: 'row', records: 'record', bays: 'bay',
  levels: 'level', tasks: 'task', steps: 'step', floors: 'floor', values: 'value', items: 'item', hours: 'hour', minutes: 'minute', years: 'year',
  faces: 'face', changes: 'change', zones: 'zone', types: 'type', docks: 'dock', waves: 'wave', profiles: 'profile', scenarios: 'scenario', sets: 'set',
  cartons: 'carton', pairs: 'pair', times: 'time', calls: 'call', topics: 'topic', devices: 'device', tickets: 'ticket', questions: 'question', answers: 'answer',
  sessions: 'session', cards: 'card', weeks: 'week', months: 'month', failures: 'failure', machines: 'machine', assets: 'asset', checks: 'check', members: 'member' };
function cogul(s) {
  return s.replace(/\{(\d+)\} ([a-z]+ )?([A-Za-z]+)\b/g, (tam, n, sifat, ad) => ADLAR[ad]
    ? '{' + n + ', plural, one {# ' + (sifat || '') + ADLAR[ad] + '} other {# ' + (sifat || '') + ad + '}}' : tam);
}
// ---------- İngilizce katalog: eski sözlükten ----------
const katalog = {};   // önceki katalog her zaman korunur; araç yalnız ekler (ikinci çalıştırmada da güvenli)
const eksik = [];
const katalogYolu = AYAR.katalog && path.join(KOK, AYAR.katalog);
if (katalogYolu && fs.existsSync(katalogYolu)) { const s = fs.readFileSync(katalogYolu, 'utf8'); Object.assign(katalog, JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1))); }
const oncekiSayi = Object.keys(katalog).length;
// Koddaki BÜTÜN __() iletileri (yalnız bu çalıştırmada dönüşenler değil) ve statik HTML metinleri
const CAGRI = /\b(__[an]?|__c)\(\s*(?:('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")\s*,\s*)?('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")/g;
const coz = (q) => q.slice(1, -1).replace(/\\(u[0-9a-fA-F]{4}|.)/g, (_, c) => c[0] === 'u' ? String.fromCharCode(parseInt(c.slice(1), 16)) : ({ n: '\n', r: '\r', t: '\t' })[c] || c);
for (const d of AYAR.kaynaklar) for (const f of globla(d)) for (const m of fs.readFileSync(f, 'utf8').matchAll(CAGRI)) {
  if (m[1] === '__c' && !m[2]) continue;
  const msg = coz(m[3]); iletiEkle(m[1] === '__c' ? coz(m[2]) + '|' + msg : msg, f);
}
// Python sunucu kaynakları (donustur_py.py sardı) ve veri değerleri (donustur_py.py .i18n-veri.json'a yazar)
for (const d of AYAR.py_kaynaklar || []) for (const f of globla(d)) for (const m of fs.readFileSync(f, 'utf8').matchAll(CAGRI)) {
  if (m[1] === '__c' && !m[2]) continue;
  iletiEkle(m[1] === '__c' ? coz(m[2]) + '|' + coz(m[3]) : coz(m[3]), f);
}
const veriYolu = path.join(KOK, '.i18n-veri.json');
if (fs.existsSync(veriYolu)) for (const [m, f] of Object.entries(JSON.parse(fs.readFileSync(veriYolu, 'utf8')))) iletiEkle(m, path.join(KOK, f));
for (const d of AYAR.html || []) for (const f of globla(d)) {
  const h = fs.readFileSync(f, 'utf8').replace(/<!--[\s\S]*?-->|<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>/gi, '');
  for (const m of h.matchAll(/<title>([\s\S]*?)<\/title>/g)) if (arayuzMetni(m[1].trim())) iletiEkle(m[1].trim(), f);
  const varlik = (x) => x.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
  for (const m of h.matchAll(/<[a-zA-Z][^>]*\sdata-i18n(?=[\s>])[^>]*>([^<]+)</g)) { const t = varlik(m[1].replace(/\s+/g, ' ').trim()); if (t) iletiEkle(t, f); }
  for (const m of h.matchAll(/<[^>]*data-i18n-attr="([^"]*)"[^>]*>/g)) for (const a of m[1].split(/\s+/)) { const v = new RegExp('\\s' + a + '="([^"]+)"').exec(m[0]); if (v) iletiEkle(varlik(v[1].trim()), f); }
}
const eskiVar = AYAR.eski_sozluk && fs.existsSync(path.join(KOK, AYAR.eski_sozluk));
let g = null;
if (eskiVar) {
  const t = fs.readFileSync(path.join(KOK, AYAR.eski_sozluk), 'utf8');
  const sozluk = JSON.parse(t.slice(t.indexOf('{'), t.lastIndexOf('}') + 1));
  g = { CEVIRI_EN: sozluk, location: { search: '?lang=en', href: 'http://x/?lang=en' }, localStorage: { setItem() {}, getItem() { return null; } },
    document: { documentElement: {}, readyState: 'loading', title: '', addEventListener() {} }, URLSearchParams };
  g.MutationObserver = class { observe() {} };
  const eski = fs.readFileSync(path.join(KOK, AYAR.eski_cevirmen || 'src/i18n/ceviri.js'), 'utf8');
  new Function('window', 'document', 'location', 'localStorage', 'MutationObserver', eski)(g, g.document, g.location, g.localStorage, g.MutationObserver);
}
for (const m of [...iletiler.keys()].sort()) {
  if (katalog[m] !== undefined) continue;
  if (!g) { eksik.push(m); continue; }
  const once = new Set(g.ceviriEksik());
  const r = g.T(m.includes('|') ? m.split('|').slice(1).join('|') : m);
  const yeniEksik = g.ceviriEksik().filter((x) => !once.has(x));
  if (r === m && (yeniEksik.length || TR.test(m))) { eksik.push(m); continue; }
  katalog[m] = cogul(r);
}
if (AYAR.katalog) {
  const yol = path.join(KOK, AYAR.katalog);
  const sirali = Object.fromEntries(Object.entries(katalog).sort((a, b) => a[0].localeCompare(b[0], 'tr')));
  if (Object.keys(sirali).length < oncekiSayi) throw new Error('katalog küçülüyor: yazılmadı');
  if (!DENE) { fs.mkdirSync(path.dirname(yol), { recursive: true }); fs.writeFileSync(yol, 'window.I18N_EN = ' + JSON.stringify(sirali, null, 1) + ';\n'); }
  fs.writeFileSync(path.join(KOK, '.i18n-eksik.json'), JSON.stringify(Object.fromEntries(eksik.map((m) => [m, [...iletiler.get(m)].join(', ')])), null, 1));
}
if (modulRapor.length) console.log('Sunucu modül düzeyinde değişkenli metin (' + modulRapor.length + '), elle ele alın:\n  ' + modulRapor.slice(0, 40).join('\n  '));
console.log(`ileti ${iletiler.size} · değişen ifade ${degisen} · katalogda ${Object.keys(katalog).length} · çevrilemeyen ${eksik.length} (.i18n-eksik.json)` + (DENE ? ' · DENEME (dosya yazılmadı)' : ''));
