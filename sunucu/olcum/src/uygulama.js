// HTTP katmanı: tarayıcıdan gelen olay/geri bildirim istekleri ve şifreli yönetim sayfaları.
// Sunucu (src/sunucu.js) ve testler aynı işleyiciyi kullanır.
import { readFile } from 'node:fs/promises';
import { createHash, timingSafeEqual } from 'node:crypto';
import * as depo from './depo.js';
import { anaSayfa, projeSayfasi, DONEMLER } from './yonetim.js';
import { ekSatir } from './ek.js';
import * as kurulum from './kurulum.js';
import * as sentetik from './sentetik.js';

const KIMLIK = /^[A-Za-z0-9_-]{8,64}$/;
// Otomatik ziyaretler ölçüme girmez: Claude'un sayfa kontrolleri ve testleri, otomatik/başsız tarayıcılar, botlar.
// İstemci (public/olcum.js) de aynı kalıpla hiç göndermez; bu satır eski betik ya da doğrudan istek için ikinci kapı.
// Adında "bot" geçmeyen araçlar da (Google-InspectionTool, GoogleOther, ChatGPT-User…): 8 Aralık 2026'da Search
// Console denetimi 26 sahte ziyaret yazdı. public/olcum.js'teki liste bununla BİREBİR aynı olmalı (test denetler).
export const OTOMASYON = /HeadlessChrome|Playwright|Puppeteer|Selenium|PhantomJS|Claude|Anthropic|Lighthouse|bot\b|crawler|spider|python-requests|curl\/|wget|node-fetch|undici|Go-http-client|axios|Google-|GoogleOther|Mediapartners-Google|APIs-Google|FeedFetcher|BingPreview|facebookexternalhit|meta-externalagent|ChatGPT-User|Perplexity-User|MistralAI-User|PTST\/|GTmetrix|Pingdom|Site24x7|StatusCake/i;

/** "https://*.ysfdurak.com" gibi kalıpları kökenle eşleştirir. */
export function kokenUyar(koken, kaliplar) {
  if (!koken) return false;
  return kaliplar.some((k) => {
    if (k === koken) return true;
    if (!k.includes('*')) return false;
    const re = new RegExp('^' + k.split('*').map((x) => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('[a-z0-9-]+') + '$');
    return re.test(koken);
  });
}

function projeAyari(projeler, ad) {
  if (!Object.hasOwn(projeler, ad)) return null; // "constructor" gibi adlar nesnenin kendi alanlarına düşmesin
  const a = projeler[ad];
  if (!a || ad.startsWith('_')) return null;
  return a.kopya ? { ...projeler[a.kopya], ...a, kopya: undefined } : a;
}

async function govdeOku(req, sinir = 16 * 1024) {
  let boyut = 0;
  const parcalar = [];
  for await (const p of req) {
    boyut += p.length;
    if (boyut > sinir) throw Object.assign(Error('İstek çok büyük.'), { kod: 413 });
    parcalar.push(p);
  }
  return Buffer.concat(parcalar).toString('utf8');
}

/**
 * @param {object} o
 * @param {{query: Function}} o.db
 * @param {string} o.tuz                 takma kimlik anahtarı (depo.kur dönüşü)
 * @param {object} o.projeler            projeler.json içeriği
 * @param {string[]} o.kokenler          izinli kökenler (ör. https://*.ysfdurak.com)
 * @param {boolean} [o.adresDenetimi]    true: proje yalnızca projeler.json'daki kendi adresinden olay gönderebilir
 * @param {{kullanici: string, sifre: string}} o.yonetim
 * @param {number} [o.dakikaSiniri]      IP başına dakikada en çok olay isteği (IP saklanmaz, yalnızca bellekte sayılır)
 * @param {number} [o.geriBildirimSiniri] IP başına 10 dakikada en çok geri bildirim
 * @param {number} [o.girisDenemeSiniri]  IP başına 15 dakikada en çok hatalı yönetim girişi; aşılınca o IP 15 dakika bekler
 * @param {(ayar: object, gun: number) => Promise<object|null>} [o.ekOku]  ortak ölçümün göremediği ek özeti okur: Pusula'da Claude kullanımı ve geri bildirim (ek.js)
 * @param {object} [o.surumler]          surumler.json içeriği (kurum kurulumlarının sürüm kontrolü)
 * @param {(metin: string) => Promise<void>} [o.haberVer]  yeni kurulum bildiriminde kısa bildirim (ör. ntfy); kurum adı dışında kişisel veri göndermez
 * @param {(ayar: object) => string} [o.icAnahtar]  kendi geri bildirimini tutan projenin iç ağ anahtarı (Pusula); boşsa uç kapalı
 * @param {number} [o.gbHaberSiniri]      günde en çok geri bildirim haberi (kayıt her zaman yapılır)
 * @param {number} [o.kurulumSiniri]      IP başına saatte en çok kurulum bildirimi
 * @param {string} [o.sentetikAnahtar]    ölçüm sağlığı testinin anahtarı (OLCUM_SENTETIK_ANAHTARI); 32 karakterden kısaysa uç kapalı
 */
export function uygulamaOlustur({ db, tuz, projeler, kokenler, adresDenetimi = true, yonetim, dakikaSiniri = 120, geriBildirimSiniri = 10, girisDenemeSiniri = 10, ekOku = async () => null, surumler = {}, haberVer = async () => {}, icAnahtar = () => '', gbHaberSiniri = 20, kurulumSiniri = 10, sentetikAnahtar = '' }) {
  let istemciKodu = null;

  /** Bellekte kayan pencere sayacı: anahtar başına `sure` ms içinde en çok `sinir` sayım. */
  function pencere(sure, sinir) {
    const sayac = new Map();
    const bak = (anahtar) => {
      const simdi = Date.now();
      let s = sayac.get(anahtar);
      if (!s || s.bitis < simdi) {
        s = { adet: 0, bitis: simdi + sure };
        sayac.set(anahtar, s);
        if (sayac.size > 10000) for (const [k, v] of sayac) if (v.bitis < simdi) sayac.delete(k);
      }
      return s;
    };
    return {
      say: (anahtar) => ++bak(anahtar).adet > sinir,
      doldu: (anahtar) => bak(anahtar).adet >= sinir,
      sifirla: (anahtar) => sayac.delete(anahtar),
    };
  }
  const olaySiniri = pencere(60e3, dakikaSiniri);
  const fbSiniri = pencere(10 * 60e3, geriBildirimSiniri);
  // Yönetim şifresine deneme-yanılma saldırısı: hatalı girişler IP başına sayılır.
  const girisSiniri = pencere(15 * 60e3, girisDenemeSiniri);
  // Kurum kurulumlarından gelen sunucu istekleri: bildirim saatte, sürüm sorusu dakikada sınırlı.
  const bildirimSiniri = pencere(60 * 60e3, kurulumSiniri);
  const surumSiniri = pencere(60e3, 30);
  // Yeni tarayıcı hatası haberi: aynı hata bir kez, toplamda günde en çok 10 haber (hata seli telefonu boğmasın).
  const hataHaberi = pencere(24 * 3600e3, 10);
  // Geri bildirim haberi: günde en çok `gbHaberSiniri`; hata haberlerinden ayrı sayılır (hata seli görüşü gizlemesin).
  // Son haber sınırın dolduğunu söyler. Haberde metin ve e-posta yok: ntfy dış servis, görüş yönetim sayfasında okunur.
  const gbHaberi = pencere(24 * 3600e3, gbHaberSiniri);
  function geriBildirimHaberi(ayar, { puan, ekran, kanal, cevapIstiyor }) {
    if (gbHaberi.doldu('gun')) return;
    gbHaberi.say('gun');
    const e = ekran ? depo.temizAd(ekran) : '';
    const parca = [
      `Yeni geri bildirim · ${ayar.ad}`,
      puan ? `${puan}/5` : 'puansız',
      e && `ekran: ${depo.ekranAdiBul(ayar.ekranlar, e) ?? e}`,
      kanal === 'claude' && "Claude'dan",
      cevapIstiyor && 'cevap bekliyor',
    ].filter(Boolean).join(' · ');
    const son = gbHaberi.doldu('gun') ? ` (bugünkü ${gbHaberSiniri} haber sınırı doldu; yenileri yönetim sayfasında)` : '';
    haberVer(parca + son).catch(() => {});
  }
  // Caddy, CF-Connecting-IP'yi yalnızca Cloudflare'den gelen isteklerde korur, diğerlerinde gerçek IP ile yeniden yazar.
  const ipBul = (req) => String(req.headers['cf-connecting-ip'] || req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();

  function yanit(res, kod, govde, basliklar = {}) {
    const metin = typeof govde === 'string' ? govde : JSON.stringify(govde);
    res.writeHead(kod, {
      'Content-Type': typeof govde === 'string' ? 'text/html; charset=utf-8' : 'application/json; charset=utf-8',
      'X-Content-Type-Options': 'nosniff',
      'Referrer-Policy': 'no-referrer',
      ...basliklar,
    });
    res.end(metin);
  }

  function yonetimDenetle(req, res) {
    const ip = ipBul(req);
    if (girisSiniri.doldu(ip)) {
      res.writeHead(429, { 'Content-Type': 'text/plain; charset=utf-8', 'Retry-After': '900', 'Cache-Control': 'no-store' });
      res.end('Çok fazla hatalı giriş denemesi. 15 dakika sonra tekrar dene.');
      return false;
    }
    const [tur, deger] = String(req.headers.authorization || '').split(' ');
    if (tur === 'Basic' && deger) {
      const [k, ...s] = Buffer.from(deger, 'base64').toString('utf8').split(':');
      const bekle = Buffer.from(`${yonetim.kullanici}:${yonetim.sifre}`);
      const gelen = Buffer.from(`${k}:${s.join(':')}`);
      if (yonetim.sifre && gelen.length === bekle.length && timingSafeEqual(gelen, bekle)) return true;
      girisSiniri.say(ip); // yalnızca bilgi gönderilip yanlış çıkan denemeler sayılır; ilk "giriş gerekli" yanıtı sayılmaz
    }
    res.writeHead(401, { 'WWW-Authenticate': 'Basic realm="Olcum", charset="UTF-8"', 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('Giriş gerekli.');
    return false;
  }

  return async function isle(req, res) {
    // "//" gibi bir adres URL'ye çevrilemez. Bu satır try dışındayken tek bir "GET //" isteği yakalanmayan hatayla bütün
    // servisi kapatıyordu (güvenlik turu, 17 Aralık 2026).
    let url;
    try { url = new URL(req.url, 'http://yerel'); } catch { return yanit(res, 400, { hata: 'Geçersiz adres.' }); }
    const yol = url.pathname;
    const koken = req.headers.origin;
    const cors = kokenUyar(koken, kokenler)
      ? { 'Access-Control-Allow-Origin': koken, Vary: 'Origin', 'Access-Control-Allow-Methods': 'POST', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400' }
      : {};
    try {
      // /healthz bütün projelerdeki ortak adres; /saglik eski adres, geri uyum için kalıyor.
      if (yol === '/healthz' || yol === '/saglik') return yanit(res, 200, { ok: true });

      if (yol === '/olcum.js' && req.method === 'GET') {
        istemciKodu ??= await readFile(new URL('../public/olcum.js', import.meta.url), 'utf8');
        res.writeHead(200, {
          'Content-Type': 'text/javascript; charset=utf-8',
          // Bütün projeler bu betiği yükler; değişiklik en geç 5 dakikada yayılsın. stale-while-revalidate:
          // süre dolunca eski kopya hemen sunulur, yenisi arka planda alınır (sayfa açılışı yavaşlamaz).
          'Cache-Control': 'public, max-age=300, stale-while-revalidate=86400',
          'Access-Control-Allow-Origin': '*',
          'Cross-Origin-Resource-Policy': 'cross-origin',
          'X-Content-Type-Options': 'nosniff',
        });
        return res.end(istemciKodu);
      }

      // Kendi geri bildirimini tutan uygulama (Pusula) yeni görüşü buradan haber verir. Yalnız iç ağ: Caddy /ic/* yolunu
      // dışarıya kapatır; ayrıca okuma anahtarı gerekir. Metin ve e-posta istenmez, gelse de kullanılmaz.
      if (yol === '/ic/geri-bildirim-haberi' && req.method === 'POST') {
        let b;
        try {
          b = JSON.parse(await govdeOku(req, 2 * 1024));
        } catch {
          return yanit(res, 404, { hata: 'Bulunamadı.' });
        }
        const ayar = typeof b?.p === 'string' && Object.hasOwn(projeler, b.p) ? projeAyari(projeler, b.p) : null;
        const anahtar = ayar?.ek ? String(icAnahtar(ayar)) : '';
        const ozet = (s) => createHash('sha256').update(s).digest();
        const gelen = String(req.headers.authorization || '').replace(/^Bearer\s+/i, '');
        if (anahtar.length < 32 || !timingSafeEqual(ozet(gelen), ozet(anahtar))) return yanit(res, 404, { hata: 'Bulunamadı.' });
        geriBildirimHaberi(ayar, { puan: Number.isInteger(b.r) && b.r >= 1 && b.r <= 5 ? b.r : null, ekran: b.s, kanal: b.k, cevapIstiyor: b.c === true });
        return yanit(res, 200, { ok: true });
      }

      if (yol === '/kurulum/v1/bildir') {
        if (req.method !== 'POST') return yanit(res, 405, { hata: 'Yalnızca POST.' });
        if (bildirimSiniri.say(ipBul(req))) return yanit(res, 429, { hata: 'Çok fazla istek.' });
        let k;
        try {
          k = kurulum.bildirimDogrula(JSON.parse(await govdeOku(req, 4 * 1024)), projeler);
        } catch (e) {
          return yanit(res, e.kod || 400, { hata: e.kod || e instanceof SyntaxError ? 'Geçersiz istek.' : e.message });
        }
        const yeni = await kurulum.bildirimYaz(db, k);
        if (yeni) haberVer(`Yeni kurulum: ${k.kurum} · ${projeler[k.proje]?.ad || k.proje} ${k.surum}`).catch(() => {});
        return yanit(res, 200, { ok: true }, { 'Cache-Control': 'no-store' });
      }

      if (yol === '/kurulum/v1/surum') {
        if (req.method !== 'GET') return yanit(res, 405, { hata: 'Yalnızca GET.' });
        if (surumSiniri.say(ipBul(req))) return yanit(res, 429, { hata: 'Çok fazla istek.' });
        const p = url.searchParams.get('p') || '';
        const s = url.searchParams.get('s') || '';
        const son = /^[a-z0-9-]{1,40}$/.test(p) && !p.startsWith('_') ? surumler[p] : null;
        if (!son) return yanit(res, 404, { hata: 'Tanınmayan proje.' }, { 'Cache-Control': 'no-store' });
        if (kurulum.SURUM.test(s)) await kurulum.surumSay(db, p, s);
        const geride = kurulum.SURUM.test(s) && kurulum.yeniMi(son.surum, s);
        return yanit(res, 200, { surum: son.surum, tarih: son.tarih, adres: son.adres, guvenlik: !!son.guvenlik && geride }, { 'Cache-Control': 'no-store' });
      }

      // Ölçüm sağlığı testi (src/sentetik.js): çalışma açma ve sonuç okuma yalnız anahtarla, sunucudan sunucuya (Origin yok).
      // Anahtar tanımlı değilse ya da yanlışsa uç yokmuş gibi 404.
      if (yol === '/v1/sentetik/baslat' || yol === '/v1/sentetik/sonuc') {
        if (olaySiniri.say(ipBul(req))) return yanit(res, 429, { hata: 'Çok fazla istek.' });
        const ozet = (x) => createHash('sha256').update(String(x)).digest();
        const gelen = String(req.headers.authorization || '').replace(/^Bearer\s+/i, '');
        if (String(sentetikAnahtar).length < 32 || !timingSafeEqual(ozet(gelen), ozet(sentetikAnahtar))) return yanit(res, 404, { hata: 'Bulunamadı.' });
        if (yol === '/v1/sentetik/baslat') {
          if (req.method !== 'POST') return yanit(res, 405, { hata: 'Yalnızca POST.' });
          return yanit(res, 200, { calisma: await sentetik.baslat(db) }, { 'Cache-Control': 'no-store' });
        }
        if (req.method !== 'GET') return yanit(res, 405, { hata: 'Yalnızca GET.' });
        const kayitlar = await sentetik.sonuc(db, url.searchParams.get('c'));
        if (!kayitlar) return yanit(res, 400, { hata: 'Geçersiz çalışma.' });
        return yanit(res, 200, { kayitlar, bekci: await sentetik.bekciDurumu(db) }, { 'Cache-Control': 'no-store' });
      }

      if (yol.startsWith('/v1/')) {
        if (req.method === 'OPTIONS') return yanit(res, cors['Access-Control-Allow-Origin'] ? 204 : 403, '', cors);
        if (req.method !== 'POST') return yanit(res, 405, { hata: 'Yalnızca POST.' }, cors);
        if (!cors['Access-Control-Allow-Origin']) return yanit(res, 403, { hata: 'Bu adresten kabul edilmiyor.' });
        const ip = ipBul(req);
        if (olaySiniri.say(ip)) return yanit(res, 429, { hata: 'Çok fazla istek.' }, cors);
        if (yol === '/v1/geri-bildirim' && fbSiniri.say(ip)) return yanit(res, 429, { hata: 'Çok fazla geri bildirim. Biraz sonra tekrar dene.' }, cors);
        let b;
        try {
          b = JSON.parse(await govdeOku(req));
        } catch (e) {
          return yanit(res, e.kod || 400, { hata: e.kod ? e.message : 'Geçersiz istek.' }, cors);
        }
        const ayar = typeof b?.p === 'string' ? projeAyari(projeler, b.p) : null;
        if (!ayar) return yanit(res, 400, { hata: 'Tanınmayan proje.' }, cors);
        if (adresDenetimi && ayar.adres && new URL(ayar.adres).origin !== koken) return yanit(res, 403, { hata: 'Proje bu adresten ölçülmez.' }, cors);
        // Ölçüm sağlığı testi: kimlik yok, olay tablosuna yazılmaz. Otomatik tarayıcıdan gelmesi beklenir (OTOMASYON'a takılmaz).
        // Açık bir çalışmaya bağlı değilse kaydedilmez; yanıt yine 200 (deneme yapan neyin tuttuğunu öğrenemesin).
        if (yol === '/v1/sentetik') {
          await sentetik.yaz(db, { c: b.c, p: b.p, s: b.s, v: b.v });
          return yanit(res, 200, { ok: true }, cors);
        }
        // Geri bildirimde boş kimlik kabul edilir: ölçüm kapalı tarayıcı kimlik üretmez (olcum.js 2).
        const kimliksiz = yol === '/v1/geri-bildirim' && (b.z === '' || b.z == null);
        if (!kimliksiz && !KIMLIK.test(String(b.z))) return yanit(res, 400, { hata: 'Geçersiz kimlik.' }, cors);

        if (yol === '/v1/olay') {
          if (!KIMLIK.test(String(b.o)) || !Array.isArray(b.e)) return yanit(res, 400, { hata: 'Geçersiz istek.' }, cors);
          // Sessizce yok sayılır (istemci yeniden denemesin diye 200).
          if (OTOMASYON.test(String(req.headers['user-agent'] || ''))) return yanit(res, 200, { ok: true, adet: 0 }, cors);
          const adet = await depo.olaylariYaz(db, tuz, b, {
            yeniHata: (h) => {
              if (hataHaberi.say('gun')) return;
              const ad = projeler[h.proje]?.ad || h.proje;
              haberVer(`Yeni tarayıcı hatası · ${ad}${h.ekran ? ' · ' + h.ekran : ''}: ${h.mesaj}${h.yer ? ' (' + h.yer + ')' : ''}`).catch(() => {});
            },
          });
          return yanit(res, 200, { ok: true, adet }, cors);
        }
        if (yol === '/v1/unut') {
          // Ölçüm kapatılınca (?olcum=kapat) tarayıcı kendi kimliğiyle gelir; o kimliğin geçmiş ziyaret kayıtları silinir.
          return yanit(res, 200, { ok: true, silinen: await depo.unut(db, tuz, String(b.z)) }, cors);
        }
        if (yol === '/v1/geri-bildirim') {
          try {
            await depo.geriBildirimYaz(db, tuz, b);
          } catch (e) {
            return yanit(res, 400, { hata: e.message }, cors);
          }
          // Otomatik tarayıcı (gece ajanı, testler) görüşü kaydedilir ama telefonu çaldırmaz.
          if (!OTOMASYON.test(String(req.headers['user-agent'] || ''))) {
            geriBildirimHaberi(ayar, { puan: Number(b.r) || null, ekran: b.s, cevapIstiyor: !!b.i });
          }
          return yanit(res, 200, { ok: true }, cors);
        }
        return yanit(res, 404, { hata: 'Bulunamadı.' }, cors);
      }

      if (yol === '/yonetim' || yol.startsWith('/yonetim/')) {
        if (!yonetimDenetle(req, res)) return;
        const gun = DONEMLER.includes(Number(url.searchParams.get('gun'))) ? Number(url.searchParams.get('gun')) : 30;
        // Referrer-Policy: same-origin. "no-referrer" olsaydı tarayıcı kendi formumuzun gönderiminde Origin: null yollar,
        // aşağıdaki CSRF denetimi de gerçek kaydı reddederdi. same-origin dış sitelere adres sızdırmaz.
        const ozelBaslik = { 'Cache-Control': 'no-store', 'X-Frame-Options': 'DENY', 'Referrer-Policy': 'same-origin', 'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'" };

        const fbYol = yol.match(/^\/yonetim\/geri-bildirim\/(\d+)$/);
        if (fbYol && req.method === 'POST') {
          // Başka siteden form gönderimini reddet (CSRF). Tarayıcı Basic Auth bilgisini başka siteden gelen isteğe de ekler;
          // bu yüzden yalnızca kendi sayfamızdan geldiği kanıtlanan gönderim kabul edilir: Sec-Fetch-Site varsa same-origin
          // olmalı, Origin olmalı ve bizim adresimiz olmalı. Origin'siz gönderim (eski/alışılmadık istemci) reddedilir.
          const host = req.headers['x-forwarded-host'] || req.headers.host;
          const site = req.headers['sec-fetch-site'];
          let kokenHost = null;
          try { kokenHost = koken ? new URL(koken).host : null; } catch { kokenHost = null; }
          if ((site && site !== 'same-origin') || !kokenHost || kokenHost !== host) return yanit(res, 403, 'Reddedildi.', ozelBaslik);
          const f = new URLSearchParams(await govdeOku(req));
          try {
            await depo.geriBildirimGuncelle(db, Number(fbYol[1]), { durum: f.get('durum'), not: f.get('not') });
          } catch (e) {
            return yanit(res, 400, kacisli(e.message), ozelBaslik);
          }
          const don = f.get('don') || '/yonetim';
          res.writeHead(303, { Location: /^\/yonetim(?:[/?]|$)/.test(don) ? don : '/yonetim', 'Cache-Control': 'no-store' });
          return res.end();
        }
        if (req.method !== 'GET') return yanit(res, 405, 'Desteklenmiyor.', ozelBaslik);

        // Ana tablo: olaylar + geri bildirimi uygulamada duran projelerin iç ağdan okunan özeti (paralel, 3 sn sınırlı).
        const genel = async () => {
          const ekli = Object.keys(projeler).filter((k) => !k.startsWith('_') && projeler[k].ek);
          const [ic, ...ek] = await Promise.all([depo.genelOzet(db, gun), ...ekli.map((k) => ekOku(projeler[k], gun))]);
          return [...ic.filter((r) => !ekli.includes(r.proje)), ...ekli.map((k, i) => ekSatir(k, ic.find((r) => r.proje === k), ek[i]))];
        };
        if (yol === '/yonetim' || yol === '/yonetim/') return yanit(res, 200, anaSayfa(projeler, await genel(), gun, { kurulumlar: await kurulum.kurulumlar(db), surumler: await kurulum.surumOzeti(db, gun), botTemizligi: await depo.botTemizligi(db), saglik: { son: await sentetik.sonBasarilar(db), bekci: await sentetik.bekciDurumu(db) }, indirme: await depo.indirmeOzeti(db, gun) }), ozelBaslik);
        if (yol === '/yonetim/kurulumlar.json') return yanit(res, 200, await kurulum.kurulumlar(db), ozelBaslik);
        if (yol === '/yonetim/ozet.json') return yanit(res, 200, await genel(), ozelBaslik);
        if (yol === '/yonetim/indirme.json') return yanit(res, 200, await depo.indirmeOzeti(db, gun), ozelBaslik);
        const p = yol.match(/^\/yonetim\/p\/([a-z0-9_-]+)(\.json)?$/);
        if (p) {
          const ayar = projeAyari(projeler, p[1]);
          if (!ayar) return yanit(res, 404, 'Proje yok.', ozelBaslik);
          const [s, ek] = await Promise.all([depo.projeOzeti(db, p[1], gun, ayar), ayar.ek ? ekOku(ayar, gun) : null]);
          if (ayar.ek) s.ek = { sayfa: ayar.ek.sayfa, okundu: !!ek, claudeKullanan: ek?.claudeKullanan ?? 0, ozellikler: (ek?.ozellikler ?? []).filter((o) => o.kanal === 'claude'), geriBildirim: { adet: ek?.geriBildirim?.adet ?? 0, ortalamaPuan: ek?.geriBildirim?.ortalamaPuan ?? null, son: (ek?.geriBildirim?.son ?? []).map((f) => ({ ...f, ekran: depo.ekranAdiBul(ayar.ekranlar, f.ekran) ?? f.ekran })) } };
          if (ayar.site || ayar.yolculuk) s.site = { ...(await depo.siteOzeti(db, p[1], gun, ayar)), tam: !!ayar.site };
          return p[2] ? yanit(res, 200, s, ozelBaslik) : yanit(res, 200, projeSayfasi(ayar.ad || p[1], s), ozelBaslik);
        }
        return yanit(res, 404, 'Bulunamadı.', ozelBaslik);
      }

      return yanit(res, 404, { hata: 'Bulunamadı.' });
    } catch (e) {
      console.error(e);
      if (!res.headersSent) yanit(res, 500, { hata: 'Sunucu hatası.' }, cors);
    }
  };
}

const kacisli = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
