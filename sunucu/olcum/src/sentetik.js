// Ölçüm sağlığı: "kimse gelmedi" ile "ölçüm bozuldu" ayrımı (18 Aralık 2026).
//
// GitHub Actions (.github/workflows/olcum-saglik.yml) gerçek bir tarayıcıyla her ölçülen projeyi ?olcum=sentetik&c=<no>
// adresiyle açar. Sayfadaki olcum.js bu işareti görünce ayrı bir kayıt gönderir (POST /v1/sentetik). Kayıt yalnız
// `sentetik` tablosuna yazılır: olay tablosuna, sayımlara, huniye hiçbir zaman girmez.
//
// Sahte kayıt engeli: çalışma numarasını yalnız anahtarı bilen iş akışı açabilir (POST /v1/sentetik/baslat) ve numara
// 15 dakika geçerlidir. Tarayıcıdan gelen kayıt açık bir numaraya bağlı değilse atılır; böylece biri sahte kayıt yazıp
// bir kesintiyi gizleyemez.
//
// Bekçi: son 26 saatte hiç sentetik kayıt gelmediyse saatlik kontrol haber verir (günde bir kez). İş akışı bozulsa ya da
// durdurulsa bile fark edilir. Hiç kayıt yokken (kurulumdan önce) sessizdir.
import { randomBytes } from 'node:crypto';

export const CALISMA = /^[a-f0-9]{32}$/;
const GECERLILIK_DK = 15;
export const BEKCI_SAAT = 26;

export async function sentetikTablolari(db) {
  // Komutlar tek tek (bazı sürücüler tek istekte birden çok komutu kabul etmez).
  await db.query('CREATE TABLE IF NOT EXISTS sentetik_calisma (no TEXT PRIMARY KEY, at TIMESTAMPTZ NOT NULL DEFAULT now())');
  await db.query(`CREATE TABLE IF NOT EXISTS sentetik (
      calisma TEXT NOT NULL,
      proje TEXT NOT NULL,
      ekran TEXT,
      surum TEXT,
      at TIMESTAMPTZ NOT NULL DEFAULT now(),
      PRIMARY KEY (calisma, proje)
    )`);
  await db.query('CREATE INDEX IF NOT EXISTS sentetik_proje_at ON sentetik (proje, at)');
}

export async function baslat(db) {
  const no = randomBytes(16).toString('hex');
  await db.query('INSERT INTO sentetik_calisma (no) VALUES ($1)', [no]);
  return no;
}

const temiz = (s, n) => String(s ?? '').toLowerCase().replace(/[^a-z0-9_:.-]/g, '_').slice(0, n);

/** Tarayıcıdan gelen kayıt. Açık (15 dakikadan yeni) bir çalışmaya bağlı değilse false. */
export async function yaz(db, { c, p, s, v }) {
  if (!CALISMA.test(String(c))) return false;
  const r = await db.query(
    `INSERT INTO sentetik (calisma, proje, ekran, surum)
     SELECT $1, $2, $3, $4 WHERE EXISTS (SELECT 1 FROM sentetik_calisma WHERE no = $1 AND at > now() - interval '${GECERLILIK_DK} minutes')
     ON CONFLICT (calisma, proje) DO NOTHING`,
    [c, p, temiz(s, 48) || null, temiz(v, 16) || null],
  );
  // pg rowCount, PGlite affectedRows döner. Aynı çalışmadan ikinci kayıt (sayfa yenilendi) 0 yazar: zararsız.
  return (r.rowCount ?? r.affectedRows ?? 0) > 0;
}

export async function sonuc(db, c) {
  if (!CALISMA.test(String(c))) return null;
  const { rows } = await db.query('SELECT proje, ekran, surum, at FROM sentetik WHERE calisma = $1 ORDER BY proje', [c]);
  return rows.map((r) => ({ proje: r.proje, ekran: r.ekran, surum: r.surum, at: new Date(r.at).toISOString() }));
}

/** Proje başına son başarılı sentetik kayıt zamanı (panel için). */
export async function sonBasarilar(db) {
  const { rows } = await db.query('SELECT proje, max(at) AS at FROM sentetik GROUP BY proje');
  return Object.fromEntries(rows.map((r) => [r.proje, new Date(r.at).toISOString()]));
}

/** Bekçi: kayıt hiç yoksa null; varsa en son kaydın kaç saat önce geldiği ve eşiği aşıp aşmadığı. */
export async function bekciDurumu(db) {
  const { rows } = await db.query('SELECT max(at) AS at FROM sentetik');
  if (!rows[0]?.at) return null;
  const saat = (Date.now() - new Date(rows[0].at).getTime()) / 3600e3;
  return { sonKayit: new Date(rows[0].at).toISOString(), saat: Math.round(saat * 10) / 10, kesinti: saat > BEKCI_SAAT };
}

/** Saatlik çağrılır; kesinti varsa günde bir kez haber verir. Son haber zamanı dönüş değeriyle tutulur. */
export async function bekci(db, haberVer, sonHaber = 0) {
  const d = await bekciDurumu(db);
  if (!d?.kesinti || Date.now() - sonHaber < 24 * 3600e3) return sonHaber;
  await haberVer(`Ölçüm testi ${Math.floor(d.saat)} saattir gelmiyor · olcum-saglik iş akışını ve olcum.js'i kontrol et (son kayıt: ${d.sonKayit.slice(0, 16).replace('T', ' ')} UTC)`);
  return Date.now();
}

export async function temizle(db, gun = 90) {
  await db.query(`DELETE FROM sentetik WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
  await db.query(`DELETE FROM sentetik_calisma WHERE at < now() - ($1 || ' days')::interval`, [String(gun)]);
}
