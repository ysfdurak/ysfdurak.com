// Canlı çekirdekle altın sorular: canli.py çağırır. node canli_soru.mjs <kök> <altın klasörü> <kaç soru> <gün sayısı>
// Kökte projenin ana dalı durur, çekirdek dosyaların yerine canlıdan indirilenler konmuştur. Karşılaştırma projenin kendi yaris.mjs'iyledir.
// Her gün başka sorular seçilir; bilinen.json'da açık yazılı soru sorulmaz. Son satır: {"kosan": n, "yanlis": [{id, alan, beklenen, gelen}]}
import { existsSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [kok, klasor, kac, gun] = process.argv.slice(2), k = resolve(kok, klasor);
const al = (ad) => import(pathToFileURL(join(k, ad)).href), oku = (ad) => JSON.parse(readFileSync(join(k, ad), 'utf8'));
const { denetle } = await al('yaris.mjs'), uyarlayici = await al('uyarlayici.mjs');
const set = oku('altin.json'), acik = new Set((existsSync(join(k, 'bilinen.json')) ? oku('bilinen.json').acik ?? [] : []).map((x) => x.soru));
const aday = set.sorular.filter((s) => s.kume === 'gundelik' && !acik.has(s.id));
const n = Math.min(+kac, aday.length), secilen = Array.from({ length: n }, (_, i) => aday[(+gun * n + i) % aday.length]);
const surum = await uyarlayici.yukle(resolve(kok)), yanlis = [];
for (const s of secilen) {
  let cevap;
  try { cevap = await uyarlayici.kostur(surum, s); } catch (e) { cevap = { hata: `çöktü: ${e.message}` }; }
  const d = denetle(s.beklenen, cevap, set.tolerans);
  if (!d.dogru) yanlis.push({ id: s.id, ...d.yanlis[0] });
}
console.log(JSON.stringify({ kosan: secilen.length, yanlis }));
