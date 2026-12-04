// Ortak ölçüm servisi (olcum.ysfdurak.com) yük testi (k6).
//
// Neden: statik siteler (Cloudflare) yükü kendileri kaldırır ama her ziyaretçinin tarayıcısı ölçüm olaylarını
// VPS'teki bu servise gönderir. Tüm sitelerdeki ziyaretçilerin yükü burada toplanır.
//
// Her sanal kullanıcı, ölçülen sitelerden birinde bir ziyaret yaşar; olcum.js'in gerçek davranışı taklit edilir:
//   - açılışta olcum.js indirilir (tarayıcı önbelleği yoksa) ve 3 sn sonra ilk paket (oturum:basla + ilk ekran),
//   - her ekran değişiminde 2 sn sonra paket, açık sekmede 20 sn'de bir süre paketi,
//   - çıkışta son paket; ziyaretlerin ~%1'i geri bildirim bırakır.
// Ziyaretçiler farklı IP'lerden gelir (CF-Connecting-IP, VPS'te Cloudflare'in verdiği başlık); tarayıcı User-Agent'ı kullanılır.
//
// Ortam: HEDEF, KISI (eşzamanlı ziyaretçi), ARTIS, SURE — calistir.sh verir.
import http from 'k6/http';
import { sleep } from 'k6';
import { Counter } from 'k6/metrics';
import exec from 'k6/execution';

const HEDEF = __ENV.HEDEF || 'http://localhost:8080';
const KISI = Number(__ENV.KISI || 5);
const ARTIS = __ENV.ARTIS || '5m';
const SURE = __ENV.SURE || '10m';

// sunucu/olcum/projeler.json'daki adresler (Origin bunlarla eşleşmeli); ağırlık: ziyaret payı tahmini
const SITELER = [
  ['ivme', 'https://ivme.ysfdurak.com', ['overview', 'tasks', 'list', 'new', 'detay', 'dashboard'], 3],
  ['diyalog', 'https://diyalog.ysfdurak.com', ['giris', 'pratik', 'sonuc'], 2],
  ['is-etudu', 'https://zaman-etudu.ysfdurak.com', ['giris', 'olcum', 'rapor'], 2],
  ['aday', 'https://aday.ysfdurak.com', ['giris', 'soru', 'sonuc'], 2],
  ['destek', 'https://destek.ysfdurak.com', ['pano', 'talep', 'rapor'], 1],
  ['emanet', 'https://emanet.ysfdurak.com', ['harita', 'kisi', 'cagri'], 1],
  ['kalkan', 'https://kalkan.ysfdurak.com', ['pano', 'bildirim', 'risk'], 1],
  ['zimmet', 'https://zimmet.ysfdurak.com', ['pano', 'teslim', 'vardiya'], 1],
  ['nabiz', 'https://nabiz.ysfdurak.com', ['kart', 'bakim', 'olgunluk'], 1],
  ['ariza', 'https://ariza.ysfdurak.com', ['liste', 'kayit'], 1],
  ['butce', 'https://butce.ysfdurak.com', ['yukle', 'sonuc'], 1],
  ['ingilizce', 'https://ingilizce-atolyesi.ysfdurak.com', ['ders', 'alistirma', 'tekrar'], 3],
  ['termin', 'https://termin.ysfdurak.com', ['giris', 'sonuc'], 1],
];
const TOPLAM = SITELER.reduce((t, s) => t + s[3], 0);
const UA = [
  'Mozilla/5.0 (Linux; Android 14; SM-A546B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36',
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0',
  'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1',
];

export const options = {
  scenarios: {
    ziyaret: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [{ duration: ARTIS, target: KISI }, { duration: SURE, target: KISI }, { duration: '1m', target: 0 }],
      gracefulRampDown: '30s',
    },
  },
  thresholds: {
    'http_req_duration{islem:olay}': ['p(95)<800'],
    hata: ['rate<0.01'],
  },
  summaryTrendStats: ['avg', 'med', 'p(90)', 'p(95)', 'p(99)', 'max'],
};

const hata = new Counter('hata');
const bekle = (a, b) => sleep(a + Math.random() * (b - a));
const sec = (x) => x[Math.floor(Math.random() * x.length)];
const kimlik = () => Array.from({ length: 22 }, () => 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-'[Math.floor(Math.random() * 64)]).join('');

function siteSec() {
  let r = Math.random() * TOPLAM;
  for (const s of SITELER) if ((r -= s[3]) < 0) return s;
  return SITELER[0];
}

function gonder(yol, govde, baslik, islem) {
  const res = http.post(HEDEF + yol, JSON.stringify(govde), { headers: baslik, tags: { islem }, timeout: '30s', responseType: 'none' });
  // 429 da hata sayılır: gerçek ziyaretçinin olayı kaybolur
  if (res.status !== 200) hata.add(1, { islem, durum: String(res.status) });
}

export default function () {
  const [proje, adres, ekranlar] = siteSec();
  const vu = exec.vu.idInTest;
  const ip = `10.${(vu >> 16) & 255}.${(vu >> 8) & 255}.${vu & 255}`;
  const baslik = { 'Content-Type': 'text/plain', Origin: adres, 'User-Agent': sec(UA), 'CF-Connecting-IP': ip };
  const z = kimlik();
  const o = kimlik();
  const temel = { p: proje, z, o, d: Math.random() < 0.85 ? 'tr' : 'en', c: Math.random() < 0.6 ? 'mobil' : 'masaustu' };

  // Betik: ilk ziyarette indirilir, sonra tarayıcı önbelleğinden gelir
  if (Math.random() < 0.5) http.get(HEDEF + '/olcum.js', { headers: { 'User-Agent': baslik['User-Agent'] }, tags: { islem: 'betik' }, responseType: 'none' });
  sleep(3);
  let ekran = sec(ekranlar);
  gonder('/v1/olay', { ...temel, k: sec(['', 'linkedin', 'google', 'dogrudan']), e: [{ a: 'oturum:basla', s: ekran }, { a: `ekran:${ekran}`, s: ekran }] }, baslik, 'olay');

  // Ziyaret: 2–8 ekran, ekranda 10–60 sn; 20 sn'de bir süre paketi
  const adim = 2 + Math.floor(Math.random() * 7);
  for (let i = 0; i < adim; i++) {
    let kalan = 10 + Math.random() * 50;
    while (kalan > 20) {
      sleep(20);
      kalan -= 20;
      gonder('/v1/olay', { ...temel, e: [{ a: 'sure', s: ekran, t: 20000 }] }, baslik, 'olay');
    }
    sleep(kalan);
    ekran = sec(ekranlar);
    const e = [{ a: `ekran:${ekran}`, s: ekran }];
    if (Math.random() < 0.3) e.push({ a: `islem:${sec(['kaydet', 'indir', 'filtre', 'gonder'])}`, s: ekran });
    bekle(1.5, 2.5);
    gonder('/v1/olay', { ...temel, e }, baslik, 'olay');
  }
  if (Math.random() < 0.01) {
    gonder('/v1/geri-bildirim', { ...temel, r: 1 + Math.floor(Math.random() * 5), m: 'Yük testi geri bildirimi' }, baslik, 'geri_bildirim');
  }
  gonder('/v1/olay', { ...temel, e: [{ a: 'oturum:bitis', s: ekran }] }, baslik, 'olay');
  bekle(5, 30); // sonraki ziyaretçi
}
