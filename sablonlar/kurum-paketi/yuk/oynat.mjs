// Katman 2: tarayıcı kaydını (HAR) yüzlerce sanal kullanıcıyla yeniden oynatır.
// Kaynak: ysfdurak.com/sablonlar/kurum-paketi/yuk/oynat.mjs (sürüm 1). Bağımlılık yok (Node 20+).
//
// Katman 1'in (tarayici.py) kaydettiği HAR, gerçek ekranın yaptığı istek dizisidir: sayfa, betikler, API çağrıları
// ve aralarındaki gerçek bekleme. Her sanal kullanıcı bu diziyi kendi çerez kavanozuyla baştan oynatır (ayrı alan /
// oturum), kullanıcılar --yayilma süresine yayılarak gelir, bekleme süreleri kayıttaki gibidir (--hiz ile ölçeklenir).
// Tarayıcı çalıştırmadan 500 kullanıcıya çıkmanın yolu budur; ekran çizimi ölçülmez, sunucu ölçülür.
//
//   node yuk/oynat.mjs --har tmp/yuk-calisan.har:8,tmp/yuk-amir.har:3,tmp/yuk-uzman.har:1 --adres http://127.0.0.1:8095 --kullanici 500 --yayilma 60 \
//       --tur 2 --anahtar $YUK_TESTI_ANAHTARI --yeni-kimlik istemciId --pid <sunucu pid> --cikti tmp/yuk-oynat.json
//
// --har: virgülle birden çok kayıt; ":sayı" ağırlıktır (8 çalışana 1 uzman gibi). Sanal kullanıcılar ağırlıkla paylaşılır.
// --yeni-kimlik: JSON gövdesindeki bu alanlara her sanal kullanıcı için yeni değer konur (tekrar eleme alanları
// aynı kalırsa sunucu ikinci isteği "zaten var" diye kısa keser ve ölçüm iyimser çıkar).
// Kimlik eşleme: kayıtta sunucunun verdiği kimlik (yanıttaki id, kod, takip, ...Id alanları) sonraki isteklerin
// adresinde ve gövdesinde geçer (POST /etiket → {id:"E-a95…"} → GET /etiket/E-a95…). Oynatmada sunucu başka kimlik
// verir; her sanal kullanıcı kayıttaki değeri kendi aldığı değerle değiştirir, tarayıcının yaptığı gibi.
// --pid: sunucunun bellek kullanımı (VmRSS) saniyede bir okunur; konteyner sınırıyla (mem_limit) karşılaştırılır.
// --kisi sicil=20001-20600: JSON gövdesindeki bu alana her sanal kullanıcı aralıktan kendi değerini koyar. Kayıt tek
// kişiyle alınır; bu olmadan 1000 sanal kullanıcı aynı kişi olur (Zimmet kurum: hepsi sicil 20042'ydi; kişi başına PIN
// önbelleği hep isabet ettiği için scrypt maliyeti ölçülmüyor, ölçüm iyimser çıkıyordu).
// --ret-alani /api/teslim/on>gecti,/api/teslim>tamam (ya da uçsuz "tamam"): kayıtta bu alan true dönmüş bir yanıt oynatmada false dönerse (iş kuralı reddi: ekipman
// başkasında, kapı geçilmedi) gerçek ekran o işlemi bırakır; sanal kullanıcı da o turdaki sonraki YAZMA isteklerini
// (POST/PUT/PATCH/DELETE: teslim, iade) reddedilen uca yeni bir istek gelene (yeni deneme: başka ekipman) kadar göndermez. Okuma istekleri ve düşünme süreleri aynen oynatılır: ekipman alamayan
// çalışan uygulamadan çıkmaz, listeye bakar; tümünü atlamak yükü üçte bire düşürüp ölçümü iyimser yapıyordu.
// Alan yerine '@durum' yazılırsa (/api/oturum>@503) o uçtaki bu HTTP durumu iş kuralı reddidir (Diyalog: aynı anda açık
// oturum sınırı dolu, 503 'yoğun'); yanıt gövdesi bakılmaz.
// '=durum' (/v1/durus>=409) aynı reddin bağımsız olanıdır: sonraki yazmalar o kayda bağlı değildir, gönderilmeye devam eder
// (Nabız: aynı ekipmanda çakışan duruş reddedilir, çalışan vardiya kontrolüne ve etikete devam eder; yük düşmez).
// --yeni-metin aciklama: gövdedeki bu metin alanlarına her istekte kısa ek konur. Kayıttaki aynı cümle her turda gönderilince
// sunucu haklı olarak "bu sorun için açık etiket var" diyordu (Nabız, 17 Aralık 2026: gece testinde %5 sahte hata).
// Ret hata sayılmaz, ayrıca sayılır (rapor.ret, uclar[].ret; atlanan yazmalar rapor.atlanan). Bu olmadan kurum kipinde (tek veritabanı, paylaşılan ekipman)
// alınamamış ekipmanın iadesi denenir ve sunucunun doğru 409'u "hata" diye sayılırdı (Zimmet kurum, Aralık 2026: %2-3).
// --giris "POST /api/oturum,POST /api/giris": kurum kipinin şifreli giriş ucu. Gerçek çalışan vardiya başında bir kez girer,
// oturum 12 saat sürer; kayıt her turda baştan oynatıldığı için her sanal kullanıcı 10 dakikada 3 kez şifre giriyordu
// (Emanet kurum, 24 Aralık 2026: 1000 kişiye 3000 scrypt; şifre özetinin işlemcisi gerçekteki yükün üç katı ölçülüyordu).
// İlk turdan sonra bu uca giden ve kayıtta oturum çerezi yazmış istek, o çerez kavanozda duruyorsa gönderilmez
// (rapor.giris_atlanan). Kayıtta çıkış varsa çerez silinir ve sonraki turda giriş yine gönderilir. İvme'nin k6 senaryosu
// aynı kuralı izliyordu (tools/yuk-testi/senaryo.js: "vardiya başında bir kez girer").
import { randomUUID } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { monitorEventLoopDelay } from 'node:perf_hooks';

const arg = (ad, vars) => { const i = process.argv.indexOf(`--${ad}`); return i > 0 ? process.argv[i + 1] : vars; };
const harYolu = arg('har');
const adres = arg('adres');
if (!harYolu || !adres) { console.error('kullanım: --har <dosya> --adres <http://...> [--kullanici 500]'); process.exit(2); }
const KULLANICI = Number(arg('kullanici', 100));
const YAYILMA = Number(arg('yayilma', 60)) * 1000;
const TUR = Number(arg('tur', 1));
const HIZ = Number(arg('hiz', 1));
const ANAHTAR = arg('anahtar', '');
const YENI = String(arg('yeni-kimlik', '')).split(',').filter(Boolean);
const YENI_METIN = String(arg('yeni-metin', '')).split(',').filter(Boolean);
const PID = arg('pid');
const GIRIS = new Set(String(arg('giris', '')).split(',').map((x) => x.trim()).filter(Boolean));
// Öğe "alan" (her uçta) ya da "/api/uc>alan" (yalnız o uçta). Aynı alan adı başka uçta başka anlam taşıyabilir:
// Zimmet'te /api/sayim'in tamam:false'u ret değil, "sayımda eksik çıktı" sonucudur (ilk CI koşusunda 1.798 yanlış ret).
const RET = String(arg('ret-alani', '')).split(',').filter(Boolean).map((x) => { const [uc, alan] = x.includes('>') ? x.split('>') : [null, x]; return { uc, alan }; });
const retAlanlari = (yol) => RET.filter((r) => !r.uc || r.uc === kalip(yol)).map((r) => r.alan);
const KISI = (() => { const m = /^(\w+)=(\d+)-(\d+)$/.exec(String(arg('kisi', ''))); return m ? { alan: m[1], bas: Number(m[2]), son: Number(m[3]) } : null; })();
// --kisi-kaydir: parçalara bölünmüş oynatmada her parça farklı kişilerle başlasın (parça 2 ⇒ 250, ...)
const KAYDIR = Number(arg('kisi-kaydir', 0));
const kisiDegeri = (no) => String(KISI.bas + ((no + KAYDIR) % (KISI.son - KISI.bas + 1)));
const EN_COK_BEKLEME = 30_000;
// --en-cok-sure: bu süreden sonra yeni istek atılmaz (ölen bir sunucuya 30 sn'lik zaman aşımlarıyla saatlerce oynatılmasın)
const EN_COK_SURE = Number(arg('en-cok-sure', 0));
const BITIS = EN_COK_SURE > 0 ? performance.now() + EN_COK_SURE * 1000 : Infinity;

const kayitlar = harYolu.split(',').map((p) => {
  const [yol, w] = p.split(/:(?=\d+$)/);
  const har = JSON.parse(readFileSync(yol, 'utf8'));
  const kok = new URL(har.log.entries[0].request.url).origin;
  const dizi = har.log.entries
    .filter((e) => new URL(e.request.url).origin === kok && !e.request.url.includes('/healthz'))
    .map((e) => ({
      zaman: Date.parse(e.startedDateTime),
      yontem: e.request.method,
      yol: new URL(e.request.url).pathname + new URL(e.request.url).search,
      tur: e.request.postData?.mimeType || '',
      govde: e.request.postData?.text,
      durum: e.response.status,
      // Kayıtta bu yanıt oturum çerezi yazdı mı (silme değil): giriş ile aynı uçtaki çıkışı ayırmak için (Emanet: ikisi de POST /api/oturum)
      cerezYazdi: (e.response.headers || []).some((h) => /^set-cookie$/i.test(h.name) && !/max-age=0/i.test(h.value) && /=[^;]+/.test(h.value.split(';')[0])),
      yanit: /json/.test(e.response.content?.mimeType || '') && (e.response.content.text || '').length < 200_000 ? e.response.content.text : null,
    }))
    .filter((e) => !(e.yontem === 'GET' && e.durum === 304))
    .sort((a, b) => a.zaman - b.zaman);
  if (!dizi.length) { console.error(`${yol}: bu kökten istek yok.`); process.exit(2); }
  return { yol, agirlik: Number(w || 1), dizi };
});
const hedef = new URL(adres).origin;
const havuz = kayitlar.flatMap((k) => Array(k.agirlik).fill(k));
// Kalıp: /api/dof/12 → /api/dof/:n; rapor uç başına toplansın
const kalip = (yol) => yol.split('?')[0].replace(/\/[0-9]+(?=\/|$)/g, '/:n').replace(/\/[A-Za-z0-9_-]{20,}(?=\/|$)/g, '/:k').replace(/\/[A-Za-z]{1,3}-[A-Za-z0-9]{8,}(?=\/|$)/g, '/:k');

const olcum = new Map(); // "GET /api/x" → { sure: [], hata: {durum: n}, ret: n }
let atlanan = 0, girisAtlanan = 0;
const kaydet = (k, ms, durum, ret = false) => {
  let o = olcum.get(k);
  if (!o) olcum.set(k, (o = { sure: [], hata: {}, ret: 0 }));
  if (ret) o.ret++;
  o.sure.push(ms);
  if (!ret && (durum >= 400 || durum === 0)) o.hata[durum] = (o.hata[durum] || 0) + 1;
};

function govdeYenile(govde, no) {
  if (!govde || (!YENI.length && !YENI_METIN.length && !KISI)) return govde;
  try {
    const j = JSON.parse(govde);
    for (const a of YENI) if (a in j) j[a] = randomUUID();
    for (const a of YENI_METIN) if (typeof j[a] === 'string' && j[a]) j[a] += ` (${randomUUID().slice(0, 8)})`;
    if (KISI && KISI.alan in j) j[KISI.alan] = kisiDegeri(no);
    return JSON.stringify(j);
  } catch { return govde; }
}

let ilkHata = null;
const uyu = (ms) => new Promise((r) => setTimeout(r, ms));

const KIMLIK_ALANI = /^(id|kod|no|takip)$|Id$|_id$/;
/** Kayıttaki ve gerçek yanıtı aynı yoldan gezer; farklı kimlik değerlerini eşler. */
function kimlikleriEsle(kayit, gercek, esle, derinlik = 0) {
  if (derinlik > 4 || !kayit || !gercek || typeof kayit !== 'object' || typeof gercek !== 'object') return;
  // Diziler gezilmez: liste sırası değişebilir, yanlış eşleme (FL-01 → FL-02) sonraki istekleri bozardı.
  if (Array.isArray(kayit) || Array.isArray(gercek)) return;
  for (const [k, v] of Object.entries(kayit)) {
    const g = gercek[k];
    if (KIMLIK_ALANI.test(k) && (typeof v === 'string' || typeof v === 'number') && String(v).length >= 3 && g != null && String(g) !== String(v)) esle.set(String(v), String(g));
    else if (v && typeof v === 'object') kimlikleriEsle(v, g, esle, derinlik + 1);
  }
}
const degistir = (metin, esle) => { if (metin == null || !esle.size) return metin; let m = metin; for (const [a, b] of esle) m = m.replaceAll(a, b); return m; };

async function sanalKullanici(no) {
  const { dizi } = havuz[no % havuz.length];
  await uyu((YAYILMA * no) / KULLANICI);
  const kavanoz = new Map();
  const esle = new Map();
  const girisCerezleri = new Set(); // ilk girişin yazdığı çerez adları
  for (let t = 0; t < TUR; t++) {
    let onceki = dizi[0].zaman;
    let reddedildi = null; // reddedilen uç ("POST /api/teslim/on"); aynı uca yeni istek yeni denemedir
    for (const e of dizi) {
      if (performance.now() > BITIS) return;
      await uyu(Math.min(EN_COK_BEKLEME, Math.max(0, e.zaman - onceki)) / HIZ);
      onceki = e.zaman;
      if (reddedildi === `${e.yontem} ${kalip(e.yol)}`) reddedildi = null;   // yeni deneme: yazmalar yeniden gönderilir
      if (reddedildi && e.yontem !== 'GET' && e.yontem !== 'HEAD') { atlanan++; continue; }
      const girisIstegi = e.cerezYazdi && GIRIS.has(`${e.yontem} ${kalip(e.yol)}`);
      if (girisIstegi && t > 0 && girisCerezleri.size && [...girisCerezleri].every((ad) => kavanoz.has(ad))) { girisAtlanan++; continue; }
      const basliklar = { cookie: [...kavanoz].map(([k, v]) => `${k}=${v}`).join('; ') };
      if (e.tur) basliklar['content-type'] = e.tur.split(';')[0];
      if (ANAHTAR) basliklar['x-yuk-testi'] = ANAHTAR;
      const t0 = performance.now();
      let durum = 0, ret = false, bagimsiz = false;
      try {
        const r = await fetch(hedef + degistir(e.yol, esle), { method: e.yontem, headers: basliklar, body: e.govde != null ? govdeYenile(degistir(e.govde, esle), no) : undefined, redirect: 'manual', signal: AbortSignal.timeout(30_000) });
        durum = r.status;
        if (retAlanlari(e.yol).some((a) => a === '@' + durum)) ret = true; // durum koduyla tanımlı iş kuralı reddi
        if (retAlanlari(e.yol).some((a) => a === '=' + durum)) ret = bagimsiz = true; // sonraki yazmalar buna bağlı değil
        for (const c of r.headers.getSetCookie()) {
          const [kv, ...ozellik] = c.split(';');
          const i = kv.indexOf('=');
          const silindi = ozellik.some((o) => /max-age=0/i.test(o.trim()));
          if (silindi) kavanoz.delete(kv.slice(0, i).trim()); else kavanoz.set(kv.slice(0, i).trim(), kv.slice(i + 1));
          if (girisIstegi && !silindi && r.ok) girisCerezleri.add(kv.slice(0, i).trim());
        }
        const govde = await r.arrayBuffer();
        if (e.yanit && r.ok && /json/.test(r.headers.get('content-type') || '')) {
          try {
            const kayit = JSON.parse(e.yanit), gercek = JSON.parse(Buffer.from(govde).toString('utf8'));
            kimlikleriEsle(kayit, gercek, esle);
            if (retAlanlari(e.yol).some((a) => kayit?.[a] === true && gercek?.[a] === false)) ret = true;
          } catch { /* JSON değil */ }
        }
      } catch (err) { durum = 0; if (!ilkHata) { ilkHata = `${e.yontem} ${e.yol}: ${err.cause?.code || err.message}`; console.error("ilk bağlantı hatası:", ilkHata); } }
      kaydet(`${e.yontem} ${kalip(e.yol)}`, performance.now() - t0, durum, ret);
      if (ret && !bagimsiz) reddedildi = `${e.yontem} ${kalip(e.yol)}`; // iş kuralı reddi: yeni denemeye kadar yazmalar gönderilmez, okumalar sürer
    }
  }
}

const bellek = [];
let zamanlayici;
if (PID) {
  const { readFile } = await import('node:fs/promises');
  zamanlayici = setInterval(async () => {
    try { const m = /VmRSS:\s+(\d+)/.exec(await readFile(`/proc/${PID}/status`, 'utf8')); if (m) bellek.push(Number(m[1]) / 1024); } catch {}
  }, 1000);
}

// İstemcinin kendi olay döngüsü gecikmesi: yük üreticisi doyarsa ölçülen süre sunucunun değil istemcinin olur.
const dongu = monitorEventLoopDelay({ resolution: 20 });
dongu.enable();
const bas = performance.now();
await Promise.all(Array.from({ length: KULLANICI }, (_, i) => sanalKullanici(i)));
const gecen = (performance.now() - bas) / 1000;
clearInterval(zamanlayici);
dongu.disable();

const yz = (d, p) => { const s = [...d].sort((a, b) => a - b); return s.length ? s[Math.min(s.length - 1, Math.round((p / 100) * (s.length - 1)))] : 0; };
const tumu = [...olcum.values()].flatMap((o) => o.sure);
const hataSayisi = [...olcum.values()].reduce((t, o) => t + Object.values(o.hata).reduce((a, b) => a + b, 0), 0);
const retSayisi = [...olcum.values()].reduce((t, o) => t + o.ret, 0);
const rapor = {
  kullanici: KULLANICI, kayitlar: kayitlar.map((k) => ({ har: k.yol, agirlik: k.agirlik, istek: k.dizi.length })), tur: TUR, yayilma_sn: YAYILMA / 1000, sure_sn: Math.round(gecen), istek: tumu.length,
  saniyede_istek: Math.round(tumu.length / gecen), p50_ms: Math.round(yz(tumu, 50)), p95_ms: Math.round(yz(tumu, 95)), p99_ms: Math.round(yz(tumu, 99)),
  hata: hataSayisi, hata_orani: +(hataSayisi / Math.max(1, tumu.length)).toFixed(4), ret: retSayisi, atlanan, giris_atlanan: girisAtlanan,
  istemci_gecikme_ms: { p99: Math.round(dongu.percentile(99) / 1e6), en_cok: Math.round(dongu.max / 1e6) },
  bellek_mb: bellek.length ? { bas: Math.round(bellek[0]), en_cok: Math.round(Math.max(...bellek)), son: Math.round(bellek.at(-1)) } : null,
  uclar: Object.fromEntries([...olcum].sort((a, b) => yz(b[1].sure, 95) - yz(a[1].sure, 95)).map(([k, o]) => [k, { n: o.sure.length, p50_ms: Math.round(yz(o.sure, 50)), p95_ms: Math.round(yz(o.sure, 95)), hata: o.hata, ret: o.ret }])),
};
console.log(`${KULLANICI} sanal kullanıcı × ${TUR} tur, ${rapor.sure_sn} sn: ${rapor.istek} istek (${rapor.saniyede_istek}/sn), p50 ${rapor.p50_ms} ms, p95 ${rapor.p95_ms} ms, p99 ${rapor.p99_ms} ms, hata ${rapor.hata} (%${(rapor.hata_orani * 100).toFixed(2)})${retSayisi ? `, iş kuralı reddi ${retSayisi} (hata değil; ${atlanan} bağımlı yazma gönderilmedi)` : ''}${girisAtlanan ? `, oturum sürdüğü için yinelenmeyen giriş ${girisAtlanan}` : ''}`);
if (rapor.bellek_mb) console.log(`sunucu belleği: başta ${rapor.bellek_mb.bas} MB, en çok ${rapor.bellek_mb.en_cok} MB, sonda ${rapor.bellek_mb.son} MB`);
console.log('en yavaş uçlar (p95):');
for (const [k, v] of Object.entries(rapor.uclar).slice(0, 8)) console.log(`  ${k.padEnd(44)} n=${String(v.n).padStart(5)} p50=${String(v.p50_ms).padStart(5)} ms p95=${String(v.p95_ms).padStart(5)} ms ${Object.keys(v.hata).length ? JSON.stringify(v.hata) : ''}`);
console.log(`istemci olay döngüsü gecikmesi: p99 ${rapor.istemci_gecikme_ms.p99} ms, en çok ${rapor.istemci_gecikme_ms.en_cok} ms${rapor.istemci_gecikme_ms.p99 > 200 ? ' (UYARI: yük üreticisi doymuş, süreler iyimser değil kötümser; --parca ile böl)' : ''}`);
const ham = arg('ham');
if (ham) writeFileSync(ham, JSON.stringify(Object.fromEntries([...olcum].map(([k, o]) => [k, { sure: o.sure.map(Math.round), hata: o.hata, ret: o.ret }]))));
const cikti = arg('cikti');
if (cikti) writeFileSync(cikti, JSON.stringify(rapor, null, 2));
process.exitCode = rapor.hata_orani > 0.01 ? 1 : 0;
