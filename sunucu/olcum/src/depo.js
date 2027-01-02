// Veri katmanı: tablolar, olay ve geri bildirim kaydı, yönetim özetleri.
// `db` yalnızca query(sql, params) → { rows } bekler: sunucuda node-postgres (pg.Pool), testte PGlite.
import { createHmac, randomBytes, randomUUID } from 'node:crypto';
import { kurulumTablolari, surumSayimTemizle } from './kurulum.js';
import { sentetikTablolari, temizle as sentetikTemizle } from './sentetik.js';

const sayi = (v) => Number(v ?? 0);

// Cihaz payı: her oturum mobil ya da masaüstüdür, paylar 100'e tamamlanır. Kurulu uygulama (PWA) bir cihaz değil açılış
// biçimidir (31 Aralık 2026): ayrı kanal sayılınca telefondaki kurulu uygulama mobil payını düşürüyordu. Cihazın içinde ayrıca gösterilir.
const CIHAZ_SIRA = ['mobil', 'masaustu', 'bilinmiyor'];
const kanalSql = (aralik) => `WITH o AS (
    SELECT proje, oturum, COALESCE(max(cihaz), 'bilinmiyor') AS cihaz, COALESCE(bool_or(ad = 'oturum:basla' AND kaynak = 'pwa'), false) AS pwa,
      min(ziyaretci) AS ziyaretci, COALESCE(sum(sure_ms) FILTER (WHERE ad = 'sure'), 0) AS sure
    FROM olay WHERE ${aralik} AND ad <> 'geri_bildirim' GROUP BY proje, oturum)
  SELECT proje, cihaz, pwa, count(DISTINCT ziyaretci) AS kisi, count(*) AS oturum, sum(sure) AS sure
  FROM o GROUP BY GROUPING SETS ((proje, cihaz), (proje, cihaz, pwa), (proje, pwa))`;
/** Tam sayı yüzdeler toplamı 100 kalsın: artan puan en büyük küsurata gider. */
export function paylar(sayilar) {
  const toplam = sayilar.reduce((t, n) => t + n, 0);
  if (!toplam) return sayilar.map(() => 0);
  const ham = sayilar.map((n) => (n * 100) / toplam);
  const pay = ham.map(Math.floor);
  const sira = ham.map((h, i) => [h - pay[i], i]).sort((a, b) => b[0] - a[0] || a[1] - b[1]);
  for (let i = 0, kalan = 100 - pay.reduce((t, n) => t + n, 0); i < kalan; i++) pay[sira[i][1]] += 1;
  return pay;
}
function kanalOzet(r) {
  const n = sayi(r?.oturum);
  return { kisi: sayi(r?.kisi), oturum: n, ortOturumSn: n ? Math.round(sayi(r.sure) / n / 1000) : 0, toplamDk: Math.round((sayi(r?.sure) / 60000) * 10) / 10 };
}
function kanallar(rows) {
  const cihazlar = rows.filter((r) => r.cihaz != null && r.pwa == null).sort((a, b) => CIHAZ_SIRA.indexOf(a.cihaz) - CIHAZ_SIRA.indexOf(b.cihaz));
  const pay = paylar(cihazlar.map((r) => sayi(r.oturum)));
  return cihazlar.map((r, i) => {
    const k = rows.find((x) => x.cihaz === r.cihaz && x.pwa === true);
    return { kanal: r.cihaz, ...kanalOzet(r), payYuzde: pay[i], kurulu: k ? kanalOzet(k) : null };
  });
}
const kuruluKisi = (rows) => sayi(rows.find((r) => r.cihaz == null && r.pwa === true)?.kisi);
export const AD = /^[a-z0-9_:-]{1,48}$/;
const TZ = 'Europe/Istanbul';
const gunSql = (kolon) => `to_char(${kolon} AT TIME ZONE '${TZ}', 'YYYY-MM-DD')`;
/**
 * Dönemin başı: bugün dahil son `gun` takvim gününün ilk anı (Türkiye saati). gun=1 → bugün 00:00, gun=7 → 6 gün önce 00:00.
 * Neden kayan 24 saat değil: günlük çubuk grafiği takvim günüyle çizilir; "son 7 gün" kayan olsaydı 8 günü kısmen kapsardı
 * ve "bugün" dün akşamki ziyaretleri de sayardı. `n`: gün sayısının SQL parametre numarası.
 */
export const donemBasi = (n) => `((date_trunc('day', now() AT TIME ZONE '${TZ}') - ((\$${n}::int - 1) || ' days')::interval) AT TIME ZONE '${TZ}')`;

export async function kur(db) {
  const sema = `
    CREATE TABLE IF NOT EXISTS ayar (anahtar TEXT PRIMARY KEY, deger TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS olay (
      id BIGSERIAL PRIMARY KEY,
      at TIMESTAMPTZ NOT NULL DEFAULT now(),
      proje TEXT NOT NULL,
      ziyaretci TEXT NOT NULL,
      oturum TEXT NOT NULL,
      ad TEXT NOT NULL,
      ekran TEXT,
      sure_ms INTEGER,
      kaynak TEXT,
      cihaz TEXT,
      dil TEXT
    );
    CREATE INDEX IF NOT EXISTS olay_proje_at ON olay (proje, at);
    CREATE TABLE IF NOT EXISTS geri_bildirim (
      id BIGSERIAL PRIMARY KEY,
      at TIMESTAMPTZ NOT NULL DEFAULT now(),
      proje TEXT NOT NULL,
      ziyaretci TEXT NOT NULL,
      puan SMALLINT,
      metin TEXT NOT NULL DEFAULT '',
      ekran TEXT,
      iletisim TEXT,
      dil TEXT,
      durum TEXT NOT NULL DEFAULT 'yeni',
      not_metni TEXT NOT NULL DEFAULT ''
    );
    CREATE INDEX IF NOT EXISTS geri_bildirim_proje_at ON geri_bildirim (proje, at);
    CREATE TABLE IF NOT EXISTS arama (
      id BIGSERIAL PRIMARY KEY,
      at TIMESTAMPTZ NOT NULL DEFAULT now(),
      proje TEXT NOT NULL,
      terim TEXT NOT NULL,
      sonuc INTEGER NOT NULL DEFAULT 0
    );
    CREATE INDEX IF NOT EXISTS arama_proje_at ON arama (proje, at);
    CREATE TABLE IF NOT EXISTS hata (
      id BIGSERIAL PRIMARY KEY,
      at TIMESTAMPTZ NOT NULL DEFAULT now(),
      proje TEXT NOT NULL,
      ekran TEXT,
      mesaj TEXT NOT NULL,
      yer TEXT NOT NULL DEFAULT '',
      cihaz TEXT,
      imza TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS hata_proje_at ON hata (proje, at);
    CREATE INDEX IF NOT EXISTS hata_proje_imza ON hata (proje, imza);
  `;
  // Komutlar tek tek çalıştırılır (bazı sürücüler tek istekte birden çok komutu kabul etmez).
  for (const komut of sema.split(';').map((k) => k.trim()).filter(Boolean)) await db.query(komut);
  await kurulumTablolari(db);
  await sentetikTablolari(db);
  await botTemizle(db);
  // Takma kimlik anahtarı: sunucuya özel, ilk açılışta üretilir, veritabanıyla birlikte yedeklenir.
  let tuz = (await db.query("SELECT deger FROM ayar WHERE anahtar = 'tuz'")).rows[0]?.deger;
  if (!tuz) {
    tuz = randomBytes(32).toString('base64url');
    await db.query("INSERT INTO ayar (anahtar, deger) VALUES ('tuz', $1) ON CONFLICT DO NOTHING", [tuz]);
    tuz = (await db.query("SELECT deger FROM ayar WHERE anahtar = 'tuz'")).rows[0].deger;
  }
  return tuz;
}

/** Tarayıcının ürettiği rastgele kimlik, sunucuya özel anahtarla bir kez daha karıştırılır: veritabanında ham kimlik durmaz. */
export const takmaAd = (tuz, ham) => createHmac('sha256', tuz).update(String(ham)).digest('base64url').slice(0, 22);

const kisalt = (s, n) => (s == null ? null : String(s).slice(0, n));
/** Olay adı küçük harfe çevrilir, izin verilmeyen karakterler "_" olur (ör. "addAction" → "addaction"). */
export const temizAd = (s) => String(s ?? '').toLowerCase().replace(/[^a-z0-9_:-]/g, '_').slice(0, 48);

/**
 * Site içi arama kelimesi. Kişisel veri gibi görünen metin (e-posta, adres, telefon ya da kimlik numarası
 * olabilecek 6+ rakam) hiç saklanmaz; kalan metin küçük harfe çevrilir, 40 karakterle sınırlanır.
 * Kelime ziyaretçi ya da oturumla ilişkilendirilmez (ayrı tablo, kimlik kolonu yok).
 */
export function aramaTerimi(ham) {
  let t = String(ham ?? '').normalize('NFC').replace(/\s+/g, ' ').trim();
  if (t.length < 2) return null;
  if (/@|https?:|www\.|\.(com|net|org|tr)\b/i.test(t)) return null;
  if ((t.match(/\d/g) || []).length >= 6) return null;
  t = t.toLocaleLowerCase('tr-TR').replace(/[^\p{L}\p{N} .+&'/-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 40).trim();
  return t.length >= 2 ? t : null;
}

/**
 * Tarayıcı hatasının iletisi (Aralık 2026, "canlıda sessiz hata"). İleti koddan gelir ama içine kullanıcının verisi
 * karışabilir (ör. JSON.parse hatası girilen metnin başını gösterir). Bu yüzden: tırnak içindeki metin yalnız kod adına
 * (değişken, alan adı) benziyorsa kalır, yoksa "…" olur; adres, e-posta ve 3+ basamaklı sayı silinir; 160 karakter.
 * Hata kaydı ziyaretçiye bağlanmaz (ayrı tablo, kimlik kolonu yok).
 */
export function hataMetni(ham) {
  let t = String(ham ?? '').normalize('NFC').replace(/\s+/g, ' ').trim().slice(0, 400);
  if (!t) return null;
  t = t
    .replace(/(['"`])(.*?)\1/g, (_, q, ic) => (/^[A-Za-z_$][\w$.]{0,40}$/.test(ic) ? q + ic + q : q + '…' + q))
    .replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, '<e-posta>')
    .replace(/\b(?:https?|blob|data|file):\S+/gi, '<adres>')
    .replace(/\d{3,}/g, '#');
  return t.slice(0, 160).trim() || null;
}

/** Hatanın yeri: yalnız dosya adı ve satır:sütun (ör. "app.js:120:5"); klasör, sorgu ve alan adı atılır. */
export function hataYeri(ham) {
  const t = String(ham ?? '');
  if (t.length > 2000) return '';   // kesilmez: kalan parça sorgunun içi olabilir, ad diye saklanırdı
  const g = t.trimEnd(), p = g.split(':');
  // Sondaki en çok iki sayı satır ve sütundur; kalanda ad ya sorgunun önünde ya en sonda durur. Her adım metni bir kez okur.
  for (let n = Math.min(2, p.length - 1); n >= 0; n--) {
    const sayi = p.slice(p.length - n);
    if (!sayi.every((x) => /^\d{1,7}$/.test(x))) continue;
    const son = p[p.length - n - 1];
    let ad = '';
    for (let k = son.search(/[?#]/); k >= 0 && !ad; k = ilkSorgu(son, k + 1)) ad = sondakiAd(son.slice(0, k));
    ad ||= sondakiAd(son);
    if (ad) return [ad, ...sayi].join(':');
  }
  return '';
}
const ilkSorgu = (s, bas) => { while (bas < s.length && s[bas] !== '?' && s[bas] !== '#') bas++; return bas < s.length ? bas : -1; };
function sondakiAd(s) {
  let k = s.length;
  while (k > 0 && s.length - k < 60 && /[A-Za-z0-9._-]/.test(s[k - 1])) k--;
  return s.slice(k);
}

/**
 * Bir tarayıcı paketindeki olayları yazar.
 * paket = { p: proje, z: ziyaretçi, o: oturum, d: dil, c: cihaz, k: kaynak, e: [{ a: ad, s: ekran, t: süre_ms }] }
 */
export async function olaylariYaz(db, tuz, paket, { yeniHata = () => {} } = {}) {
  const ziyaretci = takmaAd(tuz, paket.z);
  const oturum = takmaAd(tuz, 'o:' + paket.o);
  const dil = ['tr', 'en'].includes(paket.d) ? paket.d : null;
  const cihaz = ['mobil', 'masaustu'].includes(paket.c) ? paket.c : null;
  const kaynak = kisalt(paket.k, 64);
  let yazilan = 0;
  for (const e of paket.e.slice(0, 50)) {
    const ad = temizAd(e.a);
    if (!AD.test(ad)) continue;
    const ekran = e.s == null || e.s === '' ? null : temizAd(e.s);
    if (ad === 'ara') {
      const terim = aramaTerimi(e.m);
      if (terim) {
        const sonuc = Number.isFinite(e.n) ? Math.max(0, Math.min(9999, Math.round(e.n))) : 0;
        await db.query('INSERT INTO arama (proje, terim, sonuc) VALUES ($1,$2,$3)', [paket.p, terim, sonuc]);
      }
    }
    if (ad === 'hata') {
      // İletisi temizlenemeyen hata olay olarak da sayılmaz; aynı sayfadan en çok 5 hata gelir (olcum.js).
      const mesaj = hataMetni(e.m);
      if (!mesaj) continue;
      const yer = hataYeri(e.f);
      const imza = createHmac('sha256', 'hata').update(mesaj + '|' + yer.replace(/:\d+$/, '')).digest('base64url').slice(0, 16);
      const { rows } = await db.query('SELECT 1 FROM hata WHERE proje = $1 AND imza = $2 LIMIT 1', [paket.p, imza]);
      await db.query('INSERT INTO hata (proje, ekran, mesaj, yer, cihaz, imza) VALUES ($1,$2,$3,$4,$5,$6)', [paket.p, ekran, mesaj, yer, cihaz, imza]);
      if (!rows.length) yeniHata({ proje: paket.p, ekran, mesaj, yer });
    }
    const sure = Number.isFinite(e.t) ? Math.max(0, Math.min(Math.round(e.t), 6 * 3600e3)) : null;
    await db.query(
      'INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, kaynak, cihaz, dil) VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)',
      [paket.p, ziyaretci, oturum, ad, ekran, sure, ad === 'oturum:basla' ? kaynak : null, cihaz, dil],
    );
    yazilan++;
  }
  return yazilan;
}

/**
 * Ölçümü kapatan tarayıcının geçmiş ziyaret kayıtlarını siler (sahibin kendi denemeleri istatistiği bozmasın).
 * Kimlik yalnız o tarayıcıda durduğu için yalnız kendi kayıtlarını silebilir. Geri bildirimler silinmez (bilinçli gönderim).
 */
export async function unut(db, tuz, z) {
  const ziyaretci = takmaAd(tuz, z);
  const a = await db.query('DELETE FROM olay WHERE ziyaretci = $1', [ziyaretci]);
  await db.query('CREATE TABLE IF NOT EXISTS olay_bot (LIKE olay)');
  const b = await db.query('DELETE FROM olay_bot WHERE ziyaretci = $1', [ziyaretci]);
  return (a.affectedRows ?? a.rowCount ?? 0) + (b.affectedRows ?? b.rowCount ?? 0);
}

export function geriBildirimDogrula(g) {
  const metin = String(g.m ?? '').trim();
  const puan = g.r === undefined || g.r === null || g.r === '' ? null : Number(g.r);
  if (!metin && puan === null) throw Error('Bir puan ver ya da birkaç kelime yaz.');
  if (metin.length > 2000) throw Error('Geri bildirim en fazla 2.000 karakter olabilir.');
  if (puan !== null && !(Number.isInteger(puan) && puan >= 1 && puan <= 5)) throw Error('Puan 1 ile 5 arasında olmalı.');
  const iletisim = g.i ? String(g.i).trim().slice(0, 200) : '';
  if (iletisim && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(iletisim)) throw Error('E-posta adresi geçerli görünmüyor.');
  return { metin, puan, iletisim: iletisim || null };
}

export async function geriBildirimYaz(db, tuz, g) {
  const { metin, puan, iletisim } = geriBildirimDogrula(g);
  // Kimliksiz (ölçüm kapalı) geri bildirim: her kayda tek kullanımlık takma ad; ziyaret olaylarına bağlanmaz, huniye girmez.
  const kimliksiz = g.z === '' || g.z == null;
  const ziyaretci = takmaAd(tuz, kimliksiz ? 'anon:' + randomUUID() : g.z);
  await db.query(
    'INSERT INTO geri_bildirim (proje, ziyaretci, puan, metin, ekran, iletisim, dil) VALUES ($1,$2,$3,$4,$5,$6,$7)',
    [g.p, ziyaretci, puan, metin, g.s ? temizAd(g.s) : null, iletisim, ['tr', 'en'].includes(g.d) ? g.d : null],
  );
  if (kimliksiz) return;
  // Huniye "geri bildirim verdi" adımı olarak da girer.
  await db.query("INSERT INTO olay (proje, ziyaretci, oturum, ad, dil) VALUES ($1,$2,$3,'geri_bildirim',$4)", [
    g.p, ziyaretci, takmaAd(tuz, 'o:' + (g.o || '')), ['tr', 'en'].includes(g.d) ? g.d : null,
  ]);
}

export const DURUMLAR = { yeni: 'Yeni', inceleniyor: 'İnceleniyor', uygulandi: 'Uygulandı', uygulanmayacak: 'Uygulanmayacak' };

export async function geriBildirimGuncelle(db, id, { durum, not }) {
  if (!DURUMLAR[durum]) throw Error('Geçersiz durum.');
  await db.query('UPDATE geri_bildirim SET durum = $2, not_metni = $3 WHERE id = $1', [id, durum, String(not ?? '').slice(0, 1000)]);
}

/**
 * Eski bot ziyaretlerini ayırır (bir kez, ilk açılışta). Aralık 2026'ya kadar istemci ilk etkileşimi beklemiyordu:
 * gerçek tarayıcı kimliğiyle gelip sayfayı yalnız açan tarayıcılar ziyaretçi ve oturum sayısını şişirip ortalama süreyi
 * sıfıra çekti. İstemci artık bunları göndermiyor (olcum.js, ilk gerçek etkileşim); eski kayıtlar aynı kuralla ayrılır:
 * oturumda yalnız "oturum:basla" ve "ekran" var, 1 sn'lik bir aktif süre (sure) ya da işlem yok.
 * Silinmez, olay_bot tablosuna taşınır (geri almak: INSERT INTO olay SELECT * FROM olay_bot; DELETE FROM olay_bot;).
 * Son olayı 1 saatten yeni olan oturuma dokunulmaz (sürmekte olabilir). Sonuç ayar.bot_temizligi'nde, panelde görünür.
 */
export async function botTemizle(db, { zorla = false } = {}) {
  await db.query('CREATE TABLE IF NOT EXISTS olay_bot (LIKE olay)');
  if (!zorla && (await db.query("SELECT 1 FROM ayar WHERE anahtar = 'bot_temizligi'")).rows.length) return null;
  const { rows } = await db.query(
    `WITH bot AS (
       SELECT oturum FROM olay GROUP BY oturum
       HAVING bool_and(ad IN ('oturum:basla', 'ekran')) AND max(at) < now() - interval '1 hour'),
     tasinan AS (DELETE FROM olay WHERE oturum IN (SELECT oturum FROM bot) RETURNING *),
     eklenen AS (INSERT INTO olay_bot SELECT * FROM tasinan RETURNING oturum, proje)
     SELECT count(*) AS olay, count(DISTINCT oturum) AS oturum, count(DISTINCT proje) AS proje FROM eklenen`,
  );
  const sonuc = { tarih: new Date().toISOString(), olay: sayi(rows[0].olay), oturum: sayi(rows[0].oturum), proje: sayi(rows[0].proje) };
  await db.query(
    "INSERT INTO ayar (anahtar, deger) VALUES ('bot_temizligi', $1) ON CONFLICT (anahtar) DO UPDATE SET deger = EXCLUDED.deger",
    [JSON.stringify(sonuc)],
  );
  return sonuc;
}

export async function botTemizligi(db) {
  const deger = (await db.query("SELECT deger FROM ayar WHERE anahtar = 'bot_temizligi'")).rows[0]?.deger;
  return deger ? JSON.parse(deger) : null;
}

export async function temizle(db, gun) {
  await db.query(`DELETE FROM olay WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  await db.query(`DELETE FROM olay_bot WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  await db.query(`DELETE FROM geri_bildirim WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  await db.query(`DELETE FROM arama WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  await db.query(`DELETE FROM hata WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  // Kurulum kayıtları süreyle silinmez (yöneticinin onayıyla gönderilmiş iletişim kaydı; silme isteğiyle elle silinir).
  await surumSayimTemizle(db, gun);
  // Ölçüm sağlığı kayıtları en çok 90 gün (geçmişe dönük kesinti incelemesi için yeterli).
  await sentetikTemizle(db, Math.min(gun, 90));
}


/** Tüm projelerin kısa özeti (yönetim ana sayfası). */
export async function genelOzet(db, gun) {
  const { rows } = await db.query(
    `SELECT proje,
       count(DISTINCT ziyaretci) AS ziyaretci,
       count(DISTINCT oturum) FILTER (WHERE ad <> 'geri_bildirim') AS oturum,
       COALESCE(sum(sure_ms) FILTER (WHERE ad = 'sure'), 0) AS sure,
       count(DISTINCT ziyaretci) FILTER (WHERE ad = 'pwa:kuruldu') AS kuran,
       max(at) AS son
     FROM olay WHERE at >= ${donemBasi(1)} GROUP BY proje`,
    [String(gun)],
  );
  const fb = await db.query(
    `SELECT proje, count(*) AS adet, avg(puan) AS puan, count(*) FILTER (WHERE durum = 'yeni') AS yeni
     FROM geri_bildirim WHERE at >= ${donemBasi(1)} GROUP BY proje`,
    [String(gun)],
  );
  const geriDonen = await db.query(
    `SELECT proje, count(*) AS adet FROM (
       SELECT proje, ziyaretci FROM olay WHERE at >= ${donemBasi(1)}
       GROUP BY proje, ziyaretci HAVING count(DISTINCT ${gunSql('at')}) >= 2) x GROUP BY proje`,
    [String(gun)],
  );
  const kanalRows = (await db.query(kanalSql(`at >= ${donemBasi(1)}`), [String(gun)])).rows;
  const hataRows = (await db.query(`SELECT proje, count(*) AS adet, count(DISTINCT imza) AS tur FROM hata WHERE at >= ${donemBasi(1)} GROUP BY proje`, [String(gun)])).rows;
  const hataMap = new Map(hataRows.map((r) => [r.proje, { adet: sayi(r.adet), tur: sayi(r.tur) }]));
  const fbMap = new Map(fb.rows.map((r) => [r.proje, r]));
  const gdMap = new Map(geriDonen.rows.map((r) => [r.proje, sayi(r.adet)]));
  return rows.map((r) => {
    const f = fbMap.get(r.proje);
    return {
      proje: r.proje,
      ziyaretci: sayi(r.ziyaretci),
      oturum: sayi(r.oturum),
      geriDonen: gdMap.get(r.proje) ?? 0,
      kuran: sayi(r.kuran),
      kanallar: kanallar(kanalRows.filter((k) => k.proje === r.proje)),
      kuruluKisi: kuruluKisi(kanalRows.filter((k) => k.proje === r.proje)),
      ortOturumDk: sayi(r.oturum) ? Math.round((sayi(r.sure) / sayi(r.oturum) / 60000) * 10) / 10 : 0,
      ortOturumSn: sayi(r.oturum) ? Math.round(sayi(r.sure) / sayi(r.oturum) / 1000) : 0,
      geriBildirim: f ? sayi(f.adet) : 0,
      yeniGeriBildirim: f ? sayi(f.yeni) : 0,
      ortPuan: f && f.puan != null ? Math.round(Number(f.puan) * 10) / 10 : null,
      hata: hataMap.get(r.proje) || { adet: 0, tur: 0 },
      son: r.son,
    };
  });
}

/**
 * İndirmeye giden ziyaretçiler (olcum.js 11, 19 Aralık 2026): bütün projelerde "indir:<depo>" olayı. GitHub'ın indirme
 * sayacı bizim doğrulama indirmelerimizi ve botları da sayar; bu sayı yalnız sayfada gerçekten (etkileşimle) indirme
 * bağlantısına tıklayan kişidir. Hangi projeden (sayfadan) ve oturum hangi kaynaktan geldi diye ayrılır.
 */
export async function indirmeOzeti(db, gun) {
  const { rows } = await db.query(
    `WITH i AS (SELECT proje, ziyaretci, oturum, substr(ad, 7) AS hedef FROM olay WHERE at >= ${donemBasi(1)} AND ad LIKE 'indir:%'),
     k AS (SELECT oturum, min(COALESCE(NULLIF(kaynak, ''), 'doğrudan')) AS kaynak FROM olay
           WHERE ad = 'oturum:basla' AND oturum IN (SELECT oturum FROM i) GROUP BY oturum)
     SELECT i.hedef, i.proje, COALESCE(k.kaynak, 'bilinmiyor') AS kaynak,
       count(DISTINCT i.ziyaretci) AS kisi, count(DISTINCT i.oturum) AS oturum, count(*) AS tik
     FROM i LEFT JOIN k ON k.oturum = i.oturum GROUP BY 1, 2, 3`,
    [String(gun)],
  );
  const hedefler = new Map();
  for (const r of rows) {
    const h = hedefler.get(r.hedef) || { hedef: r.hedef, kisi: 0, oturum: 0, tik: 0, projeler: {}, kaynaklar: {} };
    // Kişi toplamı satırlardan toplanmaz (aynı kişi iki kaynaktan gelebilir); ayrı sorguyla sayılır.
    h.oturum += sayi(r.oturum);
    h.tik += sayi(r.tik);
    h.projeler[r.proje] = (h.projeler[r.proje] || 0) + sayi(r.kisi);
    h.kaynaklar[r.kaynak] = (h.kaynaklar[r.kaynak] || 0) + sayi(r.oturum);
    hedefler.set(r.hedef, h);
  }
  const kisiler = (await db.query(
    `SELECT substr(ad, 7) AS hedef, count(DISTINCT ziyaretci) AS kisi FROM olay WHERE at >= ${donemBasi(1)} AND ad LIKE 'indir:%' GROUP BY 1`,
    [String(gun)],
  )).rows;
  for (const r of kisiler) hedefler.get(r.hedef).kisi = sayi(r.kisi);
  const [toplam] = (await db.query(
    `SELECT count(DISTINCT ziyaretci) AS kisi FROM olay WHERE at >= ${donemBasi(1)} AND ad LIKE 'indir:%'`, [String(gun)])).rows;
  return {
    kisi: sayi(toplam.kisi),
    hedefler: [...hedefler.values()].sort((a, b) => b.kisi - a.kisi || b.tik - a.tik || a.hedef.localeCompare(b.hedef)),
  };
}

/** Üretilmiş ders ve menü adlarını (ders-adlari.json) projelere ekler; projeler.json'daki elle yazılan ad önceliklidir. */
export function dersAdlariniEkle(projeler, dersAdlari) {
  for (const [p, adlar] of Object.entries(dersAdlari)) {
    if (projeler[p]) projeler[p].ekranlar = { ...adlar, ...projeler[p].ekranlar };
  }
  return projeler;
}

/** Ekranın okunur adı; kayıtta yoksa null. "lab-*" gibi önekli ad, kimliği adreste değişen ekranı tek adla karşılar (31 Aralık 2026). */
export function ekranAdiBul(ekranlar, e) {
  if (!ekranlar || e == null) return null;
  if (Object.hasOwn(ekranlar, e)) return ekranlar[e];
  const onek = Object.keys(ekranlar).filter((k) => k.endsWith('*') && e.startsWith(k.slice(0, -1))).sort((a, b) => b.length - a.length)[0];
  return onek ? ekranlar[onek] : null;
}

/**
 * Aynı okunur adı taşıyan menü ekranları tek satırdır (30 Aralık 2026): Kesit ilk açılışta "ana", menüden dönünce "home"
 * gönderiyor, panelde iki ayrı "Ana sayfa" satırı çıkıyordu. Dersler ("ders:", "sayfa:") adı aynı olsa da ayrı kalır.
 */
export function ekranEsleri(ekranlar = {}) {
  const ilk = new Map(), es = {};
  for (const [e, ad] of Object.entries(ekranlar)) {
    if (/^(ders|sayfa):/.test(e) || e.endsWith('*')) continue;
    if (ilk.has(ad)) es[e] = ilk.get(ad); else ilk.set(ad, e);
  }
  return es;
}
/** ekranEsleri + önekli adlar: dönemde gelen "lab-toplam", "lab-oran" tek "Measure Lab" satırında toplanır. */
async function esHaritasi(db, p, aralik, ekranlar = {}) {
  const es = ekranEsleri(ekranlar);
  if (!Object.keys(ekranlar).some((k) => k.endsWith('*'))) return es;
  const { rows } = await db.query(`SELECT DISTINCT ekran FROM olay WHERE ${aralik} AND ekran IS NOT NULL`, p);
  for (const { ekran } of rows) {
    if (Object.hasOwn(ekranlar, ekran)) continue;
    const ad = ekranAdiBul(ekranlar, ekran);
    if (ad != null) es[ekran] = Object.keys(ekranlar).find((k) => ekranlar[k] === ad && !/^(ders|sayfa):/.test(k));
  }
  return es;
}
/** Ders geçişi ölçülmeden önceki kayıtların toplandığı satır (projeler.json "dersAyrimi": geçişin ölçülmeye başladığı an). */
export const ESKI_DERS = '_eski-dersler';
export const ESKI_DERS_ADI = "Eski ders kayıtları (24 Aralık 2026 17.00 öncesi, hangi ders olduğu bilinmiyor)";

/** Huni ifadesindeki önek ('ders:*') için LIKE kalıbı; % ve _ harfiyen aranır. */
const onekKalibi = (onek) => onek.replace(/[\\%_]/g, '\\$&') + '%';

/** Tek projenin ayrıntılı özeti. `ayar`: projeler.json'daki kayıt (huni, ekran ve olay adları). */
/**
 * Son ziyaretler (31 Aralık 2026): "Ekranlar" tablosu herkesin toplamıdır, iki kişinin gezdiği yerler tek kişinin yolu gibi okundu.
 * Burada her ziyaret ayrı satırdır. Kişi yalnız sayfadaki sırasıyla anılır ("Kişi 1"); karıştırılmış kimlik bile dışarı verilmez.
 */
export const ZIYARET_SAYISI = 40;
/** Özet tablosunda "uzun kalan" sayılan ziyaretin etkin süresi: 3 dakika. */
export const UZUN_ZIYARET_MS = 180_000;
export function ziyaretler(yeniden, ayar = {}, es = ekranEsleri(ayar.ekranlar)) {
  const kisiNo = new Map(), m = new Map();
  for (const r of [...yeniden].reverse()) {
    if (!kisiNo.has(r.ziyaretci)) kisiNo.set(r.ziyaretci, kisiNo.size + 1);
    if (!m.has(r.oturum)) m.set(r.oturum, { kisi: kisiNo.get(r.ziyaretci), basla: r.at, son: r.at, cihaz: null, kurulu: false, kurdu: false, kaynak: null, sn: 0, adimlar: [] });
    const z = m.get(r.oturum);
    z.son = r.at;
    z.cihaz = r.cihaz ?? z.cihaz;
    if (r.ad === 'oturum:basla') { z.kurulu = r.kaynak === 'pwa'; z.kaynak = r.kaynak || 'doğrudan'; }
    if (r.ad === 'pwa:kuruldu') z.kurdu = true;
    if (r.ekran == null || (r.ad !== 'ekran' && r.ad !== 'sure')) continue;
    const e = Object.hasOwn(es, r.ekran) ? es[r.ekran] : r.ekran, a = z.adimlar, ms = r.ad === 'sure' ? sayi(r.sure_ms) : 0;
    // Süre, ekranın son açılışına yazılır; açılışı dönemden önce kalan ekran kendi adımını açar.
    let x = a[a.length - 1]?.ekran === e ? a[a.length - 1] : r.ad === 'sure' ? a.findLast((y) => y.ekran === e) : null;
    if (!x) a.push((x = { ekran: e, ad: ekranAdiBul(ayar.ekranlar, e) ?? e, ms: 0 }));
    x.ms += ms;
    z.sn += ms;
  }
  return [...m.values()].reverse().sort((a, b) => new Date(b.son) - new Date(a.son))
    .map((z) => ({ ...z, sn: Math.round(z.sn / 1000), adimlar: z.adimlar.map(({ ekran, ad, ms }) => ({ ekran, ad, sn: Math.round(ms / 1000) })) }));
}

export async function projeOzeti(db, proje, gun, ayar = {}) {
  const p = [proje, String(gun)];
  const aralik = `proje = $1 AND at >= ${donemBasi(2)}`;
  const q = async (sql) => (await db.query(sql, p)).rows;

  const [genel] = await q(
    `SELECT count(DISTINCT ziyaretci) AS ziyaretci, count(DISTINCT oturum) FILTER (WHERE ad <> 'geri_bildirim') AS oturum,
       COALESCE(sum(sure_ms) FILTER (WHERE ad = 'sure'), 0) AS sure FROM olay WHERE ${aralik}`,
  );
  const [geriDonen] = await q(
    `SELECT count(*) AS adet FROM (SELECT ziyaretci FROM olay WHERE ${aralik} GROUP BY ziyaretci HAVING count(DISTINCT ${gunSql('at')}) >= 2) x`,
  );
  const gunlukRows = await q(
    `SELECT ${gunSql('at')} AS gun, count(DISTINCT ziyaretci) AS ziyaretci FROM olay WHERE ${aralik} GROUP BY 1`,
  );
  const es = await esHaritasi(db, p, aralik, ayar.ekranlar);
  const ekranRows = (await db.query(
    // Süresi olup görüntülenme kaydı olmayan oturum ekranı en az bir kez görmüştür (açılış dönemden önce kalmış ya da kaybolmuş).
    `SELECT ekran, sum(GREATEST(gor, 1)) AS goruntulenme, count(DISTINCT ziyaretci) AS kisi, sum(sure) AS sure
     FROM (SELECT CASE WHEN $4::timestamptz IS NOT NULL AND at < $4::timestamptz AND ekran LIKE 'ders:%' THEN '${ESKI_DERS}'
               ELSE COALESCE($3::jsonb ->> ekran, ekran) END AS ekran, oturum, min(ziyaretci) AS ziyaretci, count(*) FILTER (WHERE ad = 'ekran') AS gor,
             COALESCE(sum(sure_ms) FILTER (WHERE ad = 'sure'), 0) AS sure
           FROM olay WHERE ${aralik} AND ad IN ('ekran', 'sure') AND ekran IS NOT NULL GROUP BY 1, oturum) x
     GROUP BY ekran ORDER BY 4 DESC, 2 DESC`,
    [...p, JSON.stringify(es), ayar.dersAyrimi ?? null],
  )).rows;
  const olayRows = await q(
    `SELECT ad, count(*) AS adet, count(DISTINCT ziyaretci) AS kisi FROM olay
     WHERE ${aralik} AND ad NOT IN ('ekran', 'sure', 'oturum:basla', 'hata') GROUP BY ad ORDER BY count(DISTINCT ziyaretci) DESC, count(*) DESC`,
  );
  const kaynakRows = await q(
    `SELECT COALESCE(NULLIF(kaynak, ''), 'doğrudan') AS kaynak, count(DISTINCT oturum) AS oturum FROM olay
     WHERE ${aralik} AND ad = 'oturum:basla' GROUP BY 1 ORDER BY 2 DESC LIMIT 15`,
  );
  // Kurulu uygulama (PWA): kaynağı "pwa" olan oturumların kişi, oturum ve aktif süresi.
  const [kurulu] = await q(
    `WITH k AS (SELECT DISTINCT oturum FROM olay WHERE ${aralik} AND ad = 'oturum:basla' AND kaynak = 'pwa')
     SELECT count(DISTINCT o.ziyaretci) AS kisi, count(DISTINCT o.oturum) AS oturum,
       COALESCE(sum(o.sure_ms) FILTER (WHERE o.ad = 'sure'), 0) AS sure
     FROM olay o JOIN k ON k.oturum = o.oturum WHERE o.proje = $1 AND o.at >= ${donemBasi(2)}`,
  );
  const kanalRows = await q(kanalSql(aralik));
  // Son ziyaretler: oturum seçimi ve olayları tek sorguda; satır sayısı sınırlı (uzun oturum 20 saniyede bir süre yazar).
  const ziyaretRows = await q(
    `WITH s AS (SELECT oturum FROM olay WHERE ${aralik} AND ad <> 'geri_bildirim' GROUP BY oturum ORDER BY max(at) DESC, oturum LIMIT ${ZIYARET_SAYISI})
     SELECT o.oturum, o.ziyaretci, o.ad, o.ekran, o.sure_ms, o.kaynak, o.cihaz, o.at
     FROM olay o JOIN s ON s.oturum = o.oturum
     WHERE o.proje = $1 AND o.at >= ${donemBasi(2)} AND o.ad IN ('oturum:basla', 'ekran', 'sure', 'pwa:kuruldu')
     ORDER BY o.at DESC, o.id DESC LIMIT 12000`,
  );
  // Tarayıcı hataları: aynı ileti ve dosya tek satır; etkilenen kişi olay tablosundaki "hata" olayından (ileti olmadan).
  const hataRows = await q(
    `SELECT mesaj, min(yer) AS yer, count(*) AS adet, max(ekran) AS ekran, min(at) AS ilk, max(at) AS son,
       count(*) FILTER (WHERE cihaz = 'mobil') AS mobil
     FROM hata WHERE ${aralik} GROUP BY imza, mesaj ORDER BY max(at) DESC LIMIT 30`,
  );
  const [hataKisi] = await q(`SELECT count(DISTINCT ziyaretci) AS kisi FROM olay WHERE ${aralik} AND ad = 'hata'`);
  const cihazRows = await q(
    `SELECT cihaz, count(DISTINCT ziyaretci) AS kisi FROM olay WHERE ${aralik} AND cihaz IS NOT NULL GROUP BY 1 ORDER BY 2 DESC`,
  );
  const dilRows = await q(
    `SELECT dil, count(DISTINCT ziyaretci) AS kisi FROM olay WHERE ${aralik} AND dil IS NOT NULL AND ad <> 'geri_bildirim' GROUP BY 1 ORDER BY 2 DESC`,
  );

  // Huni: her adım için o adıma ulaşan kişi sayısı. Bir adım "a|b" ile birden çok olayı kabul eder; "ekran:x" ekran ziyaretidir.
  const huniTanimi = ayar.huni?.length
    ? ayar.huni
    : [['Uygulamayı açtı', 'oturum:basla'], ['Bir işlem yaptı', '*islem'], ['Geri bildirim verdi', 'geri_bildirim']];
  const huni = [];
  // Üçüncü öğe "yan": sıradaki adım değil, ayrı giriş yolu (Kesit okuma sayfası). Panelde huninin altında ayrı durur.
  for (const [etiket, ifade, tur] of huniTanimi) {
    const kosullar = [];
    const params = [...p];
    for (const parca of ifade.split('|')) {
      // Açılış kaydı dönemin dışında kalan ya da kaybolan ziyaretçi de uygulamayı açmıştır: kaydı olan herkes sayılır.
      if (parca === 'oturum:basla') kosullar.push(`ad <> 'geri_bildirim'`);
      else if (parca === '*islem') kosullar.push(`(ad NOT IN ('ekran','sure','oturum:basla','oturum:giris','geri_bildirim','hata') AND ad NOT LIKE 'indir:%' AND ad <> 'pwa:kuruldu')`);
      else if (parca === '*gecis') kosullar.push(`ad LIKE 'gecis:%'`);
      else if (parca.startsWith('ekran:') && parca.endsWith('*')) {
        // Önek (Kesit, 21 Aralık 2026): 'ekran:ders:*' herhangi bir dersi açan kişidir; ders kimlikleri yüzlerce.
        params.push(onekKalibi(parca.slice(6, -1)));
        kosullar.push(`(ad IN ('ekran', 'sure') AND ekran LIKE $${params.length} ESCAPE '\\')`);
      } else if (parca.startsWith('ekran:')) {
        params.push(parca.slice(6));
        kosullar.push(`(ad IN ('ekran', 'sure') AND ekran = $${params.length})`);
      } else if (parca.endsWith('*')) {
        params.push(onekKalibi(parca.slice(0, -1)));
        kosullar.push(`ad LIKE $${params.length} ESCAPE '\\'`);
      } else {
        params.push(parca);
        kosullar.push(`ad = $${params.length}`);
      }
    }
    const { rows } = await db.query(`SELECT count(DISTINCT ziyaretci) AS kisi FROM olay WHERE ${aralik} AND (${kosullar.join(' OR ')})`, params);
    huni.push({ adim: etiket, kisi: sayi(rows[0].kisi), ...(tur === 'yan' ? { yan: true } : {}) });
  }

  const fbRows = await q(
    `SELECT id, ${gunSql('at')} AS tarih, puan, metin, ekran, iletisim, dil, durum, not_metni FROM geri_bildirim WHERE ${aralik} ORDER BY at DESC LIMIT 200`,
  );
  const puanli = fbRows.filter((f) => f.puan != null);

  // Günlük seri: kayıt olmayan günler sıfır.
  const gunMap = new Map(gunlukRows.map((r) => [r.gun, sayi(r.ziyaretci)]));
  const fmt = new Intl.DateTimeFormat('sv-SE', { timeZone: TZ });
  const gunluk = Array.from({ length: gun }, (_, i) => {
    const g = fmt.format(new Date(Date.now() - (gun - 1 - i) * 864e5));
    return { gun: g, ziyaretci: gunMap.get(g) ?? 0 };
  });

  const ekranAdi = (e) => (e === ESKI_DERS ? ESKI_DERS_ADI : ekranAdiBul(ayar.ekranlar, e) ?? e);
  // "ders-bitti:join" → "Dersi bitirdi: INNER JOIN" (1 Ocak 2027; önce ham kimlik görünüyordu)
  const dersBitti = (a) => a.startsWith('ders-bitti:') ? `Dersi bitirdi: ${ekranAdiBul(ayar.ekranlar, 'ders:' + a.slice(11)) ?? a.slice(11)}` : null;
  const olayAdi = (a) => ayar.olaylar?.[a] ?? dersBitti(a) ?? (a === 'pwa:kuruldu' ? 'Uygulamayı cihazına kurdu' : a);
  return {
    proje,
    gun,
    ziyaretci: sayi(genel.ziyaretci),
    oturum: sayi(genel.oturum),
    geriDonen: sayi(geriDonen.adet),
    ortOturumDk: sayi(genel.oturum) ? Math.round((sayi(genel.sure) / sayi(genel.oturum) / 60000) * 10) / 10 : 0,
    ortOturumSn: sayi(genel.oturum) ? Math.round(sayi(genel.sure) / sayi(genel.oturum) / 1000) : 0,
    kurulu: {
      kisi: sayi(kurulu.kisi),
      oturum: sayi(kurulu.oturum),
      toplamDk: Math.round((sayi(kurulu.sure) / 60000) * 10) / 10,
      ortOturumSn: sayi(kurulu.oturum) ? Math.round(sayi(kurulu.sure) / sayi(kurulu.oturum) / 1000) : 0,
    },
    kanallar: kanallar(kanalRows),
    gunluk,
    ziyaretler: ziyaretler(ziyaretRows, ayar, es),
    ekranlar: ekranRows.map((r) => ({
      ekran: r.ekran,
      ad: ekranAdi(r.ekran),
      // Kayıtta okunur adı olmayan ekran (21 Aralık 2026, Diyalog): kayıttaki adlar gelen adlarla hiç eşleşmiyordu
      // ("oturum" ↔ gelen "ana_oturum"), panel ham adı gösterdi ve kimse fark etmedi. Çok sayfalı sitede sayfa adı ham kalır.
      tanimsiz: !ayar.site && r.ekran !== ESKI_DERS && ekranAdiBul(ayar.ekranlar, r.ekran) == null,
      kisi: sayi(r.kisi),
      goruntulenme: sayi(r.goruntulenme),
      toplamDk: Math.round((sayi(r.sure) / 60000) * 10) / 10,
      ortSn: sayi(r.goruntulenme) ? Math.round(sayi(r.sure) / sayi(r.goruntulenme) / 1000) : 0,
    })),
    olaylar: olayRows.map((r) => ({ olay: r.ad, ad: olayAdi(r.ad), kisi: sayi(r.kisi), adet: sayi(r.adet) })),
    hatalar: {
      kisi: sayi(hataKisi?.kisi),
      liste: hataRows.map((r) => ({ mesaj: r.mesaj, yer: r.yer, adet: sayi(r.adet), mobil: sayi(r.mobil), ekran: r.ekran ? ekranAdi(r.ekran) : '', ilk: r.ilk, son: r.son })),
    },
    huni,
    huniNotu: ayar.huniNotu ?? '',
    kaynaklar: kaynakRows.map((r) => ({ kaynak: r.kaynak, oturum: sayi(r.oturum) })),
    cihazlar: cihazRows.map((r) => ({ cihaz: r.cihaz, kisi: sayi(r.kisi) })),
    diller: dilRows.map((r) => ({ dil: r.dil, kisi: sayi(r.kisi) })),
    geriBildirim: {
      adet: fbRows.length,
      ortPuan: puanli.length ? Math.round((puanli.reduce((s, f) => s + f.puan, 0) / puanli.length) * 10) / 10 : null,
      liste: fbRows.map((f) => ({ ...f, id: sayi(f.id), ekranAdi: f.ekran ? ekranAdi(f.ekran) : '' })),
    },
  };
}

/**
 * Çok sayfalı site için ek özet (projeler.json'da "site": true): ziyaretçi siteye hangi sayfadan girdi,
 * sayfalar arasında hangi yolu izledi, nerede çıktı, hangi sayfadan hangi uygulamaya geçti ve sitede ne aradı.
 * Sayfa sırası, sunucunun olayı kaydettiği zamana (ve aynı paket içinde kayıt sırasına) göredir.
 */
export async function siteOzeti(db, proje, gun, ayar = {}) {
  const p = [proje, String(gun)];
  const aralik = `proje = $1 AND at >= ${donemBasi(2)}`;  // projeOzeti ile aynı dönem (24 Aralık 2026'ya kadar kayan 24 saatti)
  const q = async (sql) => (await db.query(sql, p)).rows;
  const ad = (e) => ekranAdiBul(ayar.ekranlar, e) ?? e;
  const es = await esHaritasi(db, p, aralik, ayar.ekranlar);
  const tek = (e) => (e != null && Object.hasOwn(es, e) ? es[e] : e);

  // Oturum başına sayfa dizisi (art arda aynı sayfa tek sayılır).
  const sayfaRows = await q(
    `SELECT oturum, ziyaretci, ekran FROM olay WHERE ${aralik} AND ad IN ('ekran', 'sure') AND ekran IS NOT NULL ORDER BY oturum, at, id`,
  );
  const kaynakRows = await q(
    `SELECT oturum, COALESCE(NULLIF(kaynak, ''), 'doğrudan') AS kaynak FROM olay WHERE ${aralik} AND ad = 'oturum:basla'`,
  );
  const gecisRows = await q(
    `SELECT oturum, ekran, ad FROM olay WHERE ${aralik} AND ad LIKE 'gecis:%'`,
  );
  const kaynakMap = new Map(kaynakRows.map((r) => [r.oturum, r.kaynak]));
  const gecenOturum = new Set(gecisRows.map((r) => r.oturum));

  // Kaynak × cihaz özeti (1 Ocak 2027): kişi İLK geldiği kaynağa yazılır. Uygulamayı kuran kişinin sonraki ziyaretleri "pwa"dır;
  // öyle sayılınca onu getiren kaynak görünmez. İlk kaynak dönemden önceki ziyaretinden de okunur.
  const oturumRows = await q(
    `SELECT oturum, min(ziyaretci) AS ziyaretci, COALESCE(max(cihaz), 'bilinmiyor') AS cihaz, COALESCE(sum(sure_ms) FILTER (WHERE ad = 'sure'), 0) AS sure
     FROM olay WHERE ${aralik} AND ad <> 'geri_bildirim' GROUP BY oturum`,
  );
  const ilkRows = await q(
    `SELECT DISTINCT ON (ziyaretci) ziyaretci, COALESCE(NULLIF(kaynak, ''), 'doğrudan') AS kaynak FROM olay
     WHERE proje = $1 AND ad = 'oturum:basla' AND ziyaretci IN (SELECT ziyaretci FROM olay WHERE ${aralik})
     ORDER BY ziyaretci, (kaynak IS NOT DISTINCT FROM 'pwa'), at, id`,
  );
  const ilkKaynak = new Map(ilkRows.map((r) => [r.ziyaretci, r.kaynak]));
  const kisiler = new Map();

  const diziler = new Map();
  for (const r of sayfaRows) {
    const d = diziler.get(r.oturum) ?? [];
    const e = tek(r.ekran);
    if (d[d.length - 1] !== e) d.push(e);
    diziler.set(r.oturum, d);
    kisiler.set(r.oturum, r.ziyaretci);
  }

  const giris = new Map(), cikis = new Map(), adim = new Map();
  for (const [oturum, d] of diziler) {
    const g = giris.get(d[0]) ?? { oturum: 0, tekSayfa: 0, uygulama: 0, kaynak: new Map() };
    g.oturum++;
    if (d.length === 1) g.tekSayfa++;
    if (gecenOturum.has(oturum)) g.uygulama++;
    const k = kaynakMap.get(oturum) ?? 'bilinmiyor';
    g.kaynak.set(k, (g.kaynak.get(k) ?? 0) + 1);
    giris.set(d[0], g);
    const son = d[d.length - 1];
    cikis.set(son, (cikis.get(son) ?? 0) + 1);
    for (let i = 1; i < d.length; i++) {
      const anahtar = d[i - 1] + '\u0000' + d[i];
      const a = adim.get(anahtar) ?? { adet: 0, kisi: new Set() };
      a.adet++;
      a.kisi.add(kisiler.get(oturum));
      adim.set(anahtar, a);
    }
  }
  const ozet = new Map();
  for (const r of oturumRows) {
    const kaynak = ilkKaynak.get(r.ziyaretci) ?? 'bilinmiyor', anahtar = kaynak + '\u0000' + r.cihaz;
    const x = ozet.get(anahtar) ?? { kaynak, cihaz: r.cihaz, kisi: new Set(), oturum: 0, ikinciEkran: 0, uzun: 0 };
    x.kisi.add(r.ziyaretci);
    x.oturum++;
    if ((diziler.get(r.oturum)?.length ?? 0) > 1) x.ikinciEkran++;
    if (sayi(r.sure) >= UZUN_ZIYARET_MS) x.uzun++;
    ozet.set(anahtar, x);
  }
  const sirala = (a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0]));

  const uygulamaRows = (await db.query(
    `SELECT COALESCE($3::jsonb ->> ekran, ekran) AS ekran, ad, count(DISTINCT oturum) AS oturum, count(DISTINCT ziyaretci) AS kisi FROM olay
     WHERE ${aralik} AND ad LIKE 'gecis:%' GROUP BY 1, 2 ORDER BY 3 DESC, 4 DESC LIMIT 30`,
    [...p, JSON.stringify(es)],
  )).rows;
  const aramaRows = !ayar.site ? [] : await q(  // arama yalnız çok sayfalı sitede var
    `SELECT terim, count(*) AS adet, max(sonuc) AS en_cok_sonuc FROM arama WHERE ${aralik} GROUP BY terim ORDER BY 2 DESC, 1 LIMIT 200`,
  );

  return {
    kaynakCihaz: [...ozet.values()].map((x) => ({ ...x, kisi: x.kisi.size }))
      .sort((a, b) => b.oturum - a.oturum || a.kaynak.localeCompare(b.kaynak) || a.cihaz.localeCompare(b.cihaz)).slice(0, 20),
    oturum: diziler.size,
    girisler: [...giris.entries()]
      .sort((a, b) => b[1].oturum - a[1].oturum || String(a[0]).localeCompare(String(b[0])))
      .slice(0, 25)
      .map(([e, g]) => ({
        ekran: e,
        ad: ad(e),
        oturum: g.oturum,
        tekSayfaYuzde: Math.round((g.tekSayfa / g.oturum) * 100),
        uygulamaYuzde: Math.round((g.uygulama / g.oturum) * 100),
        kaynaklar: [...g.kaynak.entries()].sort(sirala).slice(0, 3).map(([k, n]) => ({ kaynak: k, oturum: n })),
      })),
    gecisler: [...adim.entries()].sort((a, b) => b[1].adet - a[1].adet || b[1].kisi.size - a[1].kisi.size || a[0].localeCompare(b[0])).slice(0, 20).map(([k, n]) => {
      const [nereden, nereye] = k.split('\u0000');
      return { nereden, neredenAd: ad(nereden), nereye, nereyeAd: ad(nereye), adet: n.adet, kisi: n.kisi.size };
    }),
    cikislar: [...cikis.entries()].sort(sirala).slice(0, 15).map(([e, n]) => ({ ekran: e, ad: ad(e), oturum: n })),
    uygulamaya: uygulamaRows.map((r) => ({
      ekran: r.ekran, ad: r.ekran ? ad(r.ekran) : '–', uygulama: r.ad.slice('gecis:'.length),
      oturum: sayi(r.oturum), kisi: sayi(r.kisi),
    })),
    aramalar: aramaRows.slice(0, 20).map((r) => ({ terim: r.terim, adet: sayi(r.adet), sonuc: sayi(r.en_cok_sonuc) })),
    bulunamayan: aramaRows.filter((r) => sayi(r.en_cok_sonuc) === 0).slice(0, 20).map((r) => ({ terim: r.terim, adet: sayi(r.adet) })),
  };
}
