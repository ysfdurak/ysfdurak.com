// MCP kapısı yük testi (k6), gece yük testinde web yüküyle aynı anda.
//
// Neden (MCP turu, 19 Aralık 2026): gece yük testi yalnız arayüz trafiğini oynatıyordu; hiçbir projede MCP ucuna istek
// gitmiyordu. Oysa MCP araçlarının bir kısmı arayüzdeki tek ekrandan ağırdır (Termin'de simülasyon, Arıza Defteri'nde
// 90 günlük liste) ve kurumda birkaç kişinin asistanı aynı anda sorabilir.
//
// Her sanal kullanıcı bir asistandır: projeler.json'daki "mcp.araclar" listesinden rastgele bir salt okuma aracını
// çağırır, cevabı "okur" (5-15 sn düşünür), yeniden sorar. Durumsuz Streamable HTTP: initialize gerekmez, her istek
// tek POST'tur (sunucuların hepsi sessionIdGenerator: undefined / stateless_http).
//
// Sayılanlar: mcp_sure (istek süresi), mcp_boyut (yanıt karakteri), mcp_hata (5xx, ağ hatası, bozuk JSON-RPC ya da
// isError), mcp_sinir (429: IP başına MCP sınırı; hata sayılmaz, ayrı raporlanır: kurumda tek NAT arkasındaki
// asistanlar da aynı sınırı paylaşır).
//
// Ortam: HEDEF (kap adresi), YOL (/mcp), ANAHTAR (MCP anahtarı; boşsa başlık yok), YUK (x-yuk-testi), ARACLAR (JSON:
// [["ad", {argümanlar}], ...]), KISI, ARTIS, SURE — calistir.sh verir.
import http from 'k6/http';
import { sleep } from 'k6';
import { Counter, Rate, Trend } from 'k6/metrics';

const HEDEF = __ENV.HEDEF || 'http://localhost:8080';
const YOL = __ENV.YOL || '/mcp';
const KISI = Number(__ENV.KISI || 5);
const ARACLAR = JSON.parse(__ENV.ARACLAR || '[]');
if (!ARACLAR.length) throw new Error('ARACLAR boş: projeler.json → mcp.araclar');

const sure = new Trend('mcp_sure', true);
const boyut = new Trend('mcp_boyut');
const hata = new Rate('mcp_hata');
const sinir = new Counter('mcp_sinir');

export const options = {
  scenarios: { asistan: { executor: 'ramping-vus', startVUs: 0, stages: [{ duration: __ENV.ARTIS || '1m', target: KISI }, { duration: __ENV.SURE || '5m', target: KISI }], gracefulRampDown: '20s' } },
  thresholds: { mcp_hata: ['rate<0.01'], mcp_sure: ['p(95)<3000'] },
  discardResponseBodies: false,
};

const basliklar = { 'content-type': 'application/json', accept: 'application/json, text/event-stream' };
if (__ENV.ANAHTAR) basliklar.authorization = `Bearer ${__ENV.ANAHTAR}`;
if (__ENV.YUK) basliklar['x-yuk-testi'] = __ENV.YUK;

// Yanıt JSON ya da tek olaylı SSE olabilir (json_response kapalı sunucu)
function govde(r) {
  const t = r.body || '';
  if (t.startsWith('{')) return JSON.parse(t);
  const satir = t.split('\n').find((s) => s.startsWith('data:'));
  return satir ? JSON.parse(satir.slice(5)) : null;
}

export default function () {
  const [ad, args] = ARACLAR[Math.floor(Math.random() * ARACLAR.length)];
  const r = http.post(HEDEF + YOL, JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name: ad, arguments: args || {} } }),
    { headers: basliklar, tags: { arac: ad }, timeout: '60s' });
  sure.add(r.timings.duration, { arac: ad });
  if (r.status === 429) { sinir.add(1, { arac: ad }); sleep(30); return; }
  let kotu = r.status !== 200;
  if (!kotu) {
    try {
      const g = govde(r);
      kotu = !g || !!g.error || !!g.result?.isError;
      boyut.add((g?.result?.content?.[0]?.text || '').length, { arac: ad });
    } catch { kotu = true; }
  }
  hata.add(kotu, { arac: ad });
  if (kotu && __ENV.AYRINTI) console.warn(`mcp ${ad} ${r.status} ${(r.body || '').slice(0, 200)}`);
  sleep(5 + Math.random() * 10);   // asistan cevabı okur, kullanıcıya yazar, yeniden sorar
}
