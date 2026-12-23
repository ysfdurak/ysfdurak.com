// Sabah özeti: dünün ziyaretçi sayıları her sabah telefona (haber.js kanalları) gider. İstek: 23 Aralık 2026.
//
//  - Gün sınırı Türkiye saatiyle (depo.js'teki panel sayılarıyla aynı); kap UTC'de çalışsa da değişmez.
//  - Yanında önceki 7 günün günlük ortalaması yazar: tek günün iniş çıkışı tek başına yanıltır.
//  - Kişi toplamı verilmez: tarayıcı kimliği her alt alan adında ayrı, aynı kişi iki projede iki kez sayılır.
//  - Kimse gelmese de gider: gelmeyen özet "ziyaretçi yok" değil "servis ya da kanal bozuk" demektir.
//  - Habere kişisel veri, geri bildirim metni ve arama terimi yazılmaz (ntfy dış servis).
//  - Gönderilen gün `ayar` tablosunda durur: otomatik güncelleme servisi yeniden başlatınca ikinci kez gitmez.
import { donemBasi } from './depo.js';
import { bekciDurumu } from './sentetik.js';

const TZ = 'Europe/Istanbul';
export const BAS_SAAT = 8; // 08:00 TR
export const SON_SAAT = 12; // servis sabah kapalıysa öğlene kadar yetişir, sonra o gün atlanır
const ORT_GUN = 7;
const EN_COK_UYGULAMA = 5;

/** Türkiye saatiyle gün ("2026-12-23") ve saat. */
export function trZaman(an = new Date()) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', hourCycle: 'h23' })
    .formatToParts(an).map((x) => [x.type, x.value]));
  return { gun: `${p.year}-${p.month}-${p.day}`, saat: Number(p.hour) };
}
const oncekiGun = (gun) => new Date(Date.parse(gun + 'T00:00:00Z') - 86400e3).toISOString().slice(0, 10);
const virgullu = (n) => String(Math.round(n * 10) / 10).replace('.', ',');

/** Dünün sayıları: proje başına dünkü ziyaretçi ve önceki 7 günün günlük ortalaması. */
export async function gunlukVeri(db, projeler, disOku = async () => null) {
  // $1 = 2: dün 00:00; bugünün başı = bir gün sonrası. $2 = ORT_GUN + 2: dünden önceki 7 günün başı.
  const dun = `at >= ${donemBasi(1)} AND at < ${donemBasi(1)} + interval '1 day'`;
  const { rows } = await db.query(
    `SELECT proje, to_char(at AT TIME ZONE '${TZ}', 'YYYY-MM-DD') AS gun, count(DISTINCT ziyaretci)::int AS kisi
     FROM olay WHERE at >= ${donemBasi(2)} AND at < ${donemBasi(1)} + interval '1 day' GROUP BY 1, 2`,
    ['2', String(ORT_GUN + 2)],
  );
  const dunGun = (await db.query(`SELECT to_char(${donemBasi(1)} AT TIME ZONE '${TZ}', 'YYYY-MM-DD') AS g`, ['2'])).rows[0].g;
  const sayilar = new Map();
  const ekle = (proje, gun, kisi) => {
    const s = sayilar.get(proje) ?? { dun: 0, onceki: 0 };
    if (gun === dunGun) s.dun += kisi; else s.onceki += kisi;
    sayilar.set(proje, s);
  };
  for (const r of rows) ekle(r.proje, r.gun, r.kisi);

  // Kendi ölçümü olan proje (Pusula): özetindeki günlük diziden aynı günler alınır; bugün sayılmaz.
  const ulasilamayan = [];
  const ilkGun = new Date(Date.parse(dunGun + 'T00:00:00Z') - ORT_GUN * 86400e3).toISOString().slice(0, 10);
  for (const [k, ayar] of Object.entries(projeler)) {
    if (k.startsWith('_') || !ayar.dis) continue;
    sayilar.delete(k);
    const s = await disOku(ayar, ORT_GUN + 2);
    if (!Array.isArray(s?.gunluk)) { ulasilamayan.push(k); continue; }
    for (const d of s.gunluk) if (d.gun >= ilkGun && d.gun <= dunGun) ekle(k, d.gun, Number(d.ziyaretci) || 0);
  }

  const tek = async (sql) => (await db.query(sql, ['2'])).rows[0];
  const sayfa = await tek(`SELECT ekran, count(DISTINCT ziyaretci)::int AS kisi FROM olay
    WHERE proje = 'site' AND ad = 'ekran' AND ekran IS NOT NULL AND ${dun} GROUP BY 1 ORDER BY 2 DESC, 1 LIMIT 1`);
  const gb = (await tek(`SELECT count(*)::int AS n FROM geri_bildirim WHERE ${dun}`)).n;
  const hata = (await tek(`SELECT count(DISTINCT (proje, imza))::int AS n FROM hata WHERE ${dun}`)).n;
  return {
    gun: dunGun,
    projeler: [...sayilar].map(([proje, s]) => ({ proje, dun: s.dun, ortalama: s.onceki / ORT_GUN })),
    sayfa: sayfa ? { ekran: sayfa.ekran, kisi: sayfa.kisi } : null,
    geriBildirim: gb,
    hata,
    ulasilamayan,
    kesinti: !!(await bekciDurumu(db))?.kesinti,
  };
}

/** Telefonda okunacak kısa metin. İlk satır kilit ekranında görünür: site sayısı orada. */
export function ozetMetni(v, projeler) {
  const ad = (k) => projeler[k]?.ad || k;
  const tarih = new Intl.DateTimeFormat('tr-TR', { timeZone: 'UTC', day: 'numeric', month: 'long', weekday: 'long' }).format(new Date(v.gun + 'T00:00:00Z'));
  const site = v.projeler.find((p) => p.proje === 'site') ?? { dun: 0, ortalama: 0 };
  const uyg = v.projeler.filter((p) => p.proje !== 'site' && p.dun > 0).sort((a, b) => b.dun - a.dun || ad(a.proje).localeCompare(ad(b.proje), 'tr'));
  const satir = [`Dün siteye ${site.dun} kişi geldi (önceki 7 gün ort. ${virgullu(site.ortalama)}) · ${tarih}`];
  if (v.sayfa) satir.push(`En çok açılan: ${projeler.site?.ekranlar?.[v.sayfa.ekran] ?? v.sayfa.ekran} (${v.sayfa.kisi} kişi)`);
  if (uyg.length) {
    const kalan = uyg.length - EN_COK_UYGULAMA;
    satir.push(`Uygulamalar: ${uyg.slice(0, EN_COK_UYGULAMA).map((p) => `${ad(p.proje)} ${p.dun} (ort. ${virgullu(p.ortalama)})`).join(', ')}${kalan > 0 ? ` ve ${kalan} uygulama daha` : ''}`);
  } else satir.push('Uygulamalar: dün açan olmadı');
  const ek = [v.geriBildirim && `${v.geriBildirim} geri bildirim`, v.hata && `${v.hata} tür tarayıcı hatası`].filter(Boolean);
  if (ek.length) satir.push(ek.join(' · '));
  if (v.ulasilamayan.length) satir.push(`Okunamadı: ${v.ulasilamayan.map(ad).join(', ')}`);
  if (v.kesinti) satir.push('DİKKAT: ölçüm testi gelmiyor, sayılar eksik olabilir');
  return satir.join('\n');
}

/**
 * Birkaç dakikada bir çağrılır; sabah penceresinde o gün henüz gitmediyse gönderir. Gönderdiyse true.
 * Gün göndermeden önce ayrılır (iki süreç aynı anda çalışsa bile bir kez gider); hiçbir kanal almazsa geri bırakılır, sonraki turda yeniden denenir.
 */
export async function gunlukTuru(db, projeler, { haberVer, disOku, an = new Date() }) {
  const { gun, saat } = trZaman(an);
  if (saat < BAS_SAAT || saat >= SON_SAAT) return false;
  const { rows } = await db.query(
    `INSERT INTO ayar (anahtar, deger) VALUES ('gunluk_ozet', $1)
     ON CONFLICT (anahtar) DO UPDATE SET deger = $1 WHERE ayar.deger < $1 RETURNING deger`, [gun]);
  if (!rows.length) return false;
  let gitti = 0;
  try {
    gitti = await haberVer(ozetMetni(await gunlukVeri(db, projeler, disOku), projeler), { tikla: 'https://olcum.ysfdurak.com/yonetim?gun=7' });
  } finally {
    if (!gitti) await db.query("UPDATE ayar SET deger = $2 WHERE anahtar = 'gunluk_ozet' AND deger = $1", [gun, oncekiGun(gun)]);
  }
  return gitti > 0;
}
