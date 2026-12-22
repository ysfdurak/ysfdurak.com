// Ortak çatı paket 6: rol ve yetki. Kaynak: ysfdurak.com/sablonlar/ortak-cati/rol-yetki.mjs
// Kopya `esitle.sh` ile gelir, elle değişmez (tara.py → kopya-sapma). Bağımlılık yok.
// Kimin neyi göreceği projede yazılır (docs/ROLLER.md, proje proje kararlaştırılır); burada o kararı uygulayan parçalar var.

export const SURUM = '1.0.0';

/** Depo rolleri (docs/ROLLER.md). ust: bir üst basamak. Rol anahtarı değil, ekrandaki adların tek kaynağı. */
export const ROLLER = {
  personel: { hat: 'operasyon', tr: 'Personel', en: 'Staff', ust: 'takim_lideri' },
  takim_lideri: { hat: 'operasyon', tr: 'Takım lideri', en: 'Team leader', ust: 'operasyon_yoneticisi' },
  operasyon_yoneticisi: { hat: 'operasyon', tr: 'Operasyon yöneticisi', en: 'Operations manager', ust: 'operasyon_muduru' },
  operasyon_muduru: { hat: 'operasyon', tr: 'Operasyon müdürü', en: 'Head of operations', ust: 'direktor' },
  teknisyen: { hat: 'bakim', tr: 'Teknisyen', en: 'Technician', ust: 'bakim_takim_lideri' },
  bakim_takim_lideri: { hat: 'bakim', tr: 'Bakım takım lideri', en: 'Maintenance team leader', ust: 'muhendislik_yoneticisi' },
  muhendislik_yoneticisi: { hat: 'bakim', tr: 'Mühendislik yöneticisi', en: 'Engineering manager', ust: 'bakim_muduru' },
  bakim_muduru: { hat: 'bakim', tr: 'Bakım müdürü', en: 'Head of maintenance', ust: 'direktor' },
  vardiya_amiri: { hat: 'idari', tr: 'Vardiya amiri', en: 'Shift supervisor', ust: 'idari_yonetici' },
  idari_yonetici: { hat: 'idari', tr: 'İdari işler yöneticisi', en: 'Administrative manager', ust: 'idari_mudur' },
  idari_mudur: { hat: 'idari', tr: 'İdari işler müdürü', en: 'Head of administration', ust: 'direktor' },
  isg_uzmani: { hat: 'uzman', tr: 'İSG uzmanı', en: 'HSE specialist', ust: null },
  kalite_uzmani: { hat: 'uzman', tr: 'Kalite uzmanı', en: 'Quality specialist', ust: null },
  direktor: { hat: 'yonetim', tr: 'Direktör', en: 'Director', ust: null }
};

/** Yetki reddi 403'tür, girdi hatası 400: izleme ve istemci ikisini ayırabilsin. */
export class YetkiHatasi extends Error {
  constructor(metin = 'Bu işlem için yetkin yok.') { super(metin); this.name = 'YetkiHatasi'; this.durum = 403; this.kod = 'yetki'; }
}

/**
 * Kaydı görür mü? Genel kural (18 Aralık 2026): çalışan kendi açtığını ve kendine atananı, ekip lideri ekibininkini,
 * yönetici hepsini. kisi: {id, ekip, kapsam: 'kendi'|'ekip'|'hepsi'}; kayit: {acan, atanan (tek ya da dizi), ekip}.
 * Bilinmeyen kapsam ve ekibi yazılmamış kayıt kapalıdır (ekibi boş iş eskiden herkese açıktı).
 */
export function gorur(kisi, kayit) {
  if (!kisi?.id) return false;
  if (kisi.kapsam === 'hepsi') return true;
  const kendi = kayit.acan === kisi.id || [kayit.atanan].flat().includes(kisi.id);
  if (kisi.kapsam === 'kendi') return kendi;
  if (kisi.kapsam === 'ekip') return kendi || (kisi.ekip != null && kisi.ekip !== '' && kayit.ekip === kisi.ekip);
  return false;
}
export const gorunenler = (kisi, kayitlar, alan = x => x) => kayitlar.filter(k => gorur(kisi, alan(k)));

/**
 * PIN / parola deneme sayacı. Sayaç doğrulamadan ÖNCE artar: aynı anda gelen 99 deneme kilidi aşamaz ("oku, bekle, yaz"
 * yarışı). Doğru giriş sayacı sıfırlar; kilitliyken doğru PIN de geçmez. Başarılı girişler sayılmaz.
 * depo: Map benzeri {get, set, delete}; kalıcı olması istenirse proje kendi deposunu verir.
 * → {tamam, kilitli, kalan}
 */
export function denemeSayaci({ sinir = 5, kilitMs = 15 * 60_000, simdi = Date.now, depo = new Map() } = {}) {
  return async function dene(kim, dogrula) {
    const t = simdi(), o = depo.get(kim), k = o && t - o.son < kilitMs ? o : { sayi: 0, son: t };
    if (k.sayi >= sinir) return { tamam: false, kilitli: true, kalan: 0 };
    const sayi = k.sayi + 1;
    depo.set(kim, { sayi, son: t });
    let dogru = false;
    try { dogru = await dogrula(); } catch (e) { const s = depo.get(kim); if (s) depo.set(kim, { sayi: Math.max(0, s.sayi - 1), son: s.son }); throw e; }
    if (dogru) { depo.delete(kim); return { tamam: true, kilitli: false, kalan: sinir }; }
    return { tamam: false, kilitli: sayi >= sinir, kalan: Math.max(0, sinir - sayi) };
  };
}
