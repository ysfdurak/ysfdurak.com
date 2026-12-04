// Parçalara bölünmüş oynatmanın (oynat.mjs --ham) sonuçlarını tek rapora birleştirir.
//   node birlestir.mjs <çıktı.json> <parça1.json> <ham1.json> [<parça2.json> <ham2.json> ...]
// Yüzdelikler ham süreler birleştirilerek yeniden hesaplanır (parça yüzdeliklerinin ortalaması alınmaz).
import { readFileSync, writeFileSync } from 'node:fs';

const [cikti, ...dosyalar] = process.argv.slice(2);
const parcalar = [];
for (let i = 0; i < dosyalar.length; i += 2) parcalar.push({ rapor: JSON.parse(readFileSync(dosyalar[i], 'utf8')), ham: JSON.parse(readFileSync(dosyalar[i + 1], 'utf8')) });
const yz = (d, p) => { const s = [...d].sort((a, b) => a - b); return s.length ? s[Math.min(s.length - 1, Math.round((p / 100) * (s.length - 1)))] : 0; };
const uclar = new Map();
for (const { ham } of parcalar) for (const [k, o] of Object.entries(ham)) {
  const u = uclar.get(k) || { sure: [], hata: {}, ret: 0 };
  u.sure.push(...o.sure);
  u.ret += o.ret || 0;
  for (const [d, n] of Object.entries(o.hata)) u.hata[d] = (u.hata[d] || 0) + n;
  uclar.set(k, u);
}
const tumu = [...uclar.values()].flatMap((u) => u.sure);
const hata = [...uclar.values()].reduce((t, u) => t + Object.values(u.hata).reduce((a, b) => a + b, 0), 0);
const ret = [...uclar.values()].reduce((t, u) => t + u.ret, 0);
const sure = Math.max(...parcalar.map((p) => p.rapor.sure_sn));
const rapor = {
  kullanici: parcalar.reduce((t, p) => t + p.rapor.kullanici, 0), parca: parcalar.length, tur: parcalar[0].rapor.tur, sure_sn: sure, istek: tumu.length,
  saniyede_istek: Math.round(tumu.length / sure), p50_ms: yz(tumu, 50), p95_ms: yz(tumu, 95), p99_ms: yz(tumu, 99),
  hata, hata_orani: +(hata / Math.max(1, tumu.length)).toFixed(4), ret, atlanan: parcalar.reduce((t, p) => t + (p.rapor.atlanan || 0), 0),
  istemci_gecikme_ms: { p99: Math.max(...parcalar.map((p) => p.rapor.istemci_gecikme_ms?.p99 || 0)), en_cok: Math.max(...parcalar.map((p) => p.rapor.istemci_gecikme_ms?.en_cok || 0)) },
  uclar: Object.fromEntries([...uclar].sort((a, b) => yz(b[1].sure, 95) - yz(a[1].sure, 95)).map(([k, u]) => [k, { n: u.sure.length, p50_ms: yz(u.sure, 50), p95_ms: yz(u.sure, 95), hata: u.hata, ret: u.ret }])),
};
writeFileSync(cikti, JSON.stringify(rapor, null, 2));
console.log(`${rapor.kullanici} kullanıcı (${rapor.parca} parça): ${rapor.istek} istek, p50 ${rapor.p50_ms} ms, p95 ${rapor.p95_ms} ms, p99 ${rapor.p99_ms} ms, hata ${hata} (%${(rapor.hata_orani * 100).toFixed(2)}), istemci gecikmesi p99 ${rapor.istemci_gecikme_ms.p99} ms${ret ? `, iş kuralı reddi ${ret}` : ''}`);
