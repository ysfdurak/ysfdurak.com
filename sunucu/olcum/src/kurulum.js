// Kurulum bildirimi ve sürüm kontrolü (kurum kurulumlarındaki "Tanımlar → Kurulum ve sürüm").
// Uygulamalar bu uçlara SUNUCUDAN bağlanır (tarayıcıdan değil); bu yüzden köken (CORS) denetimi yoktur,
// IP başına hız sınırı vardır ve IP saklanmaz.
//  POST /kurulum/v1/bildir  → yönetici onaylayınca bir kez: { p, surum, kimlik, kurum, iletisim?, not?, dil? }
//  GET  /kurulum/v1/surum?p=ivme&s=1.0.0 → { surum, tarih, adres, guvenlik }; yalnız "gün + proje + sürüm" sayısı tutulur.
// Sürüm listesi: surumler.json (yeni sürümde güncellenir, güvenlik düzeltmesi "guvenlik": true).

const TZ = 'Europe/Istanbul';
export const SURUM = /^\d{1,4}\.\d{1,4}\.\d{1,4}$/;
const KIMLIK = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const temiz = (v, n) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);

export async function kurulumTablolari(db) {
  await db.query(`CREATE TABLE IF NOT EXISTS kurulum (
    kimlik TEXT PRIMARY KEY,
    proje TEXT NOT NULL,
    surum TEXT NOT NULL,
    kurum TEXT NOT NULL,
    iletisim TEXT,
    not_metni TEXT NOT NULL DEFAULT '',
    dil TEXT,
    ilk_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    son_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    adet INTEGER NOT NULL DEFAULT 1
  )`);
  await db.query(`CREATE TABLE IF NOT EXISTS surum_sayim (
    gun TEXT NOT NULL,
    proje TEXT NOT NULL,
    surum TEXT NOT NULL,
    adet INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (gun, proje, surum)
  )`);
}

/** Sürüm karşılaştırma: "1.10.0" > "1.9.3". */
export function yeniMi(son, kurulu) {
  const p = (s) => String(s).split('.').map((x) => parseInt(x, 10) || 0);
  const a = p(son), b = p(kurulu);
  for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] > b[i];
  return false;
}

export function bildirimDogrula(b, projeler) {
  const p = String(b?.p ?? '');
  if (!/^[a-z0-9-]{1,40}$/.test(p) || p.startsWith('_') || !Object.hasOwn(projeler, p)) throw Error('Tanınmayan proje.');
  if (!SURUM.test(String(b.surum))) throw Error('Geçersiz sürüm.');
  if (!KIMLIK.test(String(b.kimlik))) throw Error('Geçersiz kimlik.');
  const kurum = temiz(b.kurum, 120);
  if (kurum.length < 2) throw Error('Kurum adı gerekli.');
  const iletisim = temiz(b.iletisim, 200);
  if (iletisim && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(iletisim)) throw Error('E-posta adresi geçerli görünmüyor.');
  return { proje: p, surum: String(b.surum), kimlik: String(b.kimlik), kurum, iletisim: iletisim || null, not: temiz(b.not, 1000), dil: ['tr', 'en'].includes(b.dil) ? b.dil : null };
}

/** Aynı kurulum (kimlik) yeniden bildirirse yeni kayıt açılmaz; bilgiler güncellenir, sayaç artar. @returns {boolean} yeni kayıt mı */
export async function bildirimYaz(db, k) {
  const r = await db.query(
    `INSERT INTO kurulum (kimlik, proje, surum, kurum, iletisim, not_metni, dil) VALUES ($1,$2,$3,$4,$5,$6,$7)
     ON CONFLICT (kimlik) DO UPDATE SET surum=EXCLUDED.surum, kurum=EXCLUDED.kurum, iletisim=EXCLUDED.iletisim,
       not_metni=EXCLUDED.not_metni, dil=EXCLUDED.dil, son_at=now(), adet=kurulum.adet+1
     RETURNING adet`,
    [k.kimlik, k.proje, k.surum, k.kurum, k.iletisim, k.not, k.dil],
  );
  return r.rows[0].adet === 1;
}

export async function surumSay(db, proje, surum) {
  await db.query(
    `INSERT INTO surum_sayim (gun, proje, surum, adet) VALUES (to_char(now() AT TIME ZONE '${TZ}', 'YYYY-MM-DD'), $1, $2, 1)
     ON CONFLICT (gun, proje, surum) DO UPDATE SET adet = surum_sayim.adet + 1`,
    [proje, surum],
  );
}

export async function kurulumlar(db) {
  return (await db.query(
    `SELECT proje, surum, kurum, iletisim, not_metni, dil, adet,
       to_char(ilk_at AT TIME ZONE '${TZ}', 'YYYY-MM-DD') AS ilk, to_char(son_at AT TIME ZONE '${TZ}', 'YYYY-MM-DD') AS son
     FROM kurulum ORDER BY son_at DESC LIMIT 500`,
  )).rows;
}

/** Son `gun` günde proje ve sürüm başına sürüm kontrolü sayısı ve bu sorulara yanıt veren gün sayısı. */
export async function surumOzeti(db, gun) {
  return (await db.query(
    `SELECT proje, surum, SUM(adet)::int AS soru, COUNT(*)::int AS gun_sayisi, MAX(gun) AS son
     FROM surum_sayim WHERE gun >= to_char((now() - (($1::int - 1) || ' days')::interval) AT TIME ZONE '${TZ}', 'YYYY-MM-DD')
     GROUP BY proje, surum ORDER BY proje, surum DESC`,
    [String(gun)],
  )).rows;
}

export async function surumSayimTemizle(db, gun) {
  await db.query(`DELETE FROM surum_sayim WHERE gun < to_char((now() - ($1 || ' days')::interval) AT TIME ZONE '${TZ}', 'YYYY-MM-DD')`, [String(gun)]);
}
