// Ortak çatı paket 1: içe aktarma (CSV, Excel'den kopyalanan metin). Kaynak: ysfdurak.com/sablonlar/ice-aktarma/ice-aktarma.klasik.cjs
// ÜRETİLMİŞ DOSYA: klasik-uret.mjs, ice-aktarma.mjs'ten üretir; tek fark "export" yerine sondaki IceAktarma nesnesi.
(function (kok) {
'use strict';
// Projeye `bash sablonlar/ice-aktarma/esitle.sh <proje> <hedef>` ile kopyalanır; kopya elle değiştirilmez (haftalık
// taramadaki "kopya-sapma" kuralı kaynaktan ayrılan kopyayı bildirir). Python eşi: ice_aktarma.py (aynı davranış, aynı
// vakalar: vakalar.json). Bağımlılık yok; tarayıcıda ve Node'da aynı dosya çalışır. Metin üretmez, kod döndürür:
// hata `IceAktarmaHatasi.kod`, atlanan satır `neden`; proje bunları kendi i18n'iyle yazar (HATA_METINLERI Türkçe varsayılan).
//
// Hata defterinden gelen kurallar (her birinin testi vakalar.json'da):
//   (a) Kodlama: UTF-8 BOM, UTF-16 LE/BE BOM, katı UTF-8, olmazsa Windows-1254 (Türkçe Excel). NUL bayt: metin değil.
//   (b) Başlık anahtarı: İ/I önce i olur, sonra küçültülür ("ID" → "id", "ıd" değil); BOM ve U+0307 atılır.
//   (c) Sayı arayüz dilinin yazımıyla okunur; iki türlü okunabilen ("1.500" dil bilinmezken) tahmin edilmez: "belirsiz".
//   (d) Sessiz atma yok: satır/bayt sınırı hata verir, atlanan her satır Excel satır numarası ve nedeniyle döner.
//   (e) Şablonun örnek satırı (ÖRNEK-1, sample-2) kayıt olmaz.  (f) Ayraç bir kez, bütün tablodan seçilir.
//   (g) Metin metin kalır (baştaki sıfır korunur; tür dönüştürme yok).  (h) Başlık ilk satırda olmak zorunda değil.
//   (i) Dışa aktarma geri okunur: csvHucre formül korumasını (') koyar, tabloOku geri alır.
// 1.2.0 (27 Aralık 2026 zor veri turu, ortak kural K4): bozuk dosya sessizce okunmaz.
//   (j) Ayraç: üstteki rapor adı ve alttaki dip satırı oylamaya katılmaz; ondalık virgül ayraç sayılmaz; iki aday yakınsa
//       seçim `uyarilar`da döner (ayracSec).  (k) Alan sayısı başlıkla tutmayan satır kaydırılmaz: atlanır, sayılır, hücreleriyle
//       döner; satırların çoğu tutmuyorsa `baslik-uyusmuyor` hatası.  (l) Dosya sonuna kadar kapanmayan tırnak hatadır
//       (`kapanmayan-tirnak`); tırnak içindeki satır sonu ve ayraç geçerlidir.  (m) Bütün hücreleri sayı ya da tarih olan ilk
//       satır başlık yapılmaz (`baslik-yok-gibi`).  (n) Yarım kalmış UTF-8 Windows-1254 diye okunmaz (`kodlama`); başka kod
//       sayfası izi `kodlama-supheli` uyarısıdır.

const SURUM = '1.2.0';
const SINIRLAR = { bayt: 50 * 1024 * 1024, satir: 100000, hucre: 32767 };   // hücre: Excel'in hücre sınırı

const HATA_METINLERI = {
  'bos': 'Dosya boş: okunacak satır yok.',
  'xlsx': 'Bu bir Excel çalışma kitabı (.xlsx); CSV olarak kaydedip yükleyin.',
  'xls': 'Eski Excel (.xls) ya da parola korumalı dosya; .xlsx ya da CSV olarak kaydedip yükleyin.',
  'metin-degil': 'Dosya metin değil (program, resim ya da bozuk dosya).',
  'kodlama': 'Dosyanın karakter kodlaması bozuk.',
  'bayt-siniri': 'Dosya çok büyük.',
  'satir-siniri': 'Dosyada sınırdan fazla satır var; hiçbiri alınmadı, dosyayı bölün.',
  'baslik-yok': 'Başlık satırı bulunamadı.',
  'kapanmayan-tirnak': 'Açılan tırnak dosyanın sonuna kadar kapanmıyor; dosya okunmadı.',
  'baslik-uyusmuyor': 'Başlık satırı veriyle uyuşmuyor: satırların çoğunda alan sayısı başlıktakinden farklı (başlık satırı ya da ayraç yanlış olabilir).',
  // atlanan satır nedenleri
  'bos-satir': 'Boş satır.',
  'ornek': 'Şablondaki örnek satır; silin ya da kendi verinizle değiştirin.',
  'uzun-hucre': 'Hücre çok uzun; kısaltılmadan alınmadı.',
  'alan-fazla': 'Satırda başlıktakinden fazla alan var; sütunlar kaymasın diye alınmadı.',
  'alan-eksik': 'Satırda başlıktakinden az alan var; alınmadı.'
};

/** Kodlu hata: `kod` (yukarıdaki anahtarlar) ve `ayrinti` (ör. {sinir, bulunan}). */
class IceAktarmaHatasi extends Error {
  constructor(kod, ayrinti = {}) { super(HATA_METINLERI[kod] || kod); this.name = 'IceAktarmaHatasi'; this.kod = kod; this.ayrinti = ayrinti; }
}

// Python'un str.strip ile aynı karakterler (JS trim'i daha çok karakter siler; iki uygulama aynı kalsın diye açık küme)
const BOSLUK = ' \t\r\n\u00a0';
const kirp = s => { let a = 0, b = s.length; while (a < b && BOSLUK.includes(s[a])) a++; while (b > a && BOSLUK.includes(s[b - 1])) b--; return s.slice(a, b); };
const bosMu = s => kirp(s) === '';

/* ------------------------------------------------------------------ (a) Baytlardan metne */

/** Baytları metne çevirir: {metin, kodlama}. kodlama: utf-8-bom | utf-16le | utf-16be | utf-8 | windows-1254. */
function metinCoz(baytlar) {
  const b = baytlar instanceof Uint8Array ? baytlar : new Uint8Array(baytlar);
  if (!b.length) throw new IceAktarmaHatasi('bos');
  const coz = (kod, parca) => { try { return new TextDecoder(kod, { fatal: true }).decode(parca); } catch { throw new IceAktarmaHatasi('kodlama'); } };
  if (b[0] === 0xEF && b[1] === 0xBB && b[2] === 0xBF) return { metin: coz('utf-8', b.subarray(3)), kodlama: 'utf-8-bom' };
  if (b[0] === 0xFF && b[1] === 0xFE) return { metin: coz('utf-16le', b.subarray(2)), kodlama: 'utf-16le' };
  if (b[0] === 0xFE && b[1] === 0xFF) return { metin: coz('utf-16be', b.subarray(2)), kodlama: 'utf-16be' };
  if (b[0] === 0x50 && b[1] === 0x4B) throw new IceAktarmaHatasi('xlsx');
  if (b[0] === 0xD0 && b[1] === 0xCF && b[2] === 0x11 && b[3] === 0xE0) throw new IceAktarmaHatasi('xls');
  // NUL bayt ya da ilk 4 KB'ta %5'ten çok denetim karakteri: metin değil (BOM'suz UTF-16 da buraya düşer; Excel BOM yazar)
  if (b.includes(0)) throw new IceAktarmaHatasi('metin-degil');
  const n = Math.min(b.length, 4096); let denetim = 0;
  for (let i = 0; i < n; i++) if (b[i] < 9 || (b[i] > 13 && b[i] < 32)) denetim++;
  if (denetim * 20 > n) throw new IceAktarmaHatasi('metin-degil');
  try { return { metin: new TextDecoder('utf-8', { fatal: true }).decode(b), kodlama: 'utf-8' }; }
  catch {
    // Yüksek baytların çoğu geçerli UTF-8 dizisiyse dosya yarım kalmış UTF-8'dir: 1254 diye okumak her Türkçe harfi bozar ("Ã¼")
    if (yuksekBaytlar(b).utf8) throw new IceAktarmaHatasi('kodlama', { neden: 'utf8-bozuk' });
    return { metin: new TextDecoder('windows-1254').decode(b), kodlama: 'windows-1254' };
  }
}

// İlk 256 KB'taki 0x80 üstü baytların dökümü (iki eş aynı sayar): utf8 = geçerli çok baytlı UTF-8 dizisi en az 2 ve yüksek
// baytların en az dörtte üçü bu dizilerde; tanimsiz = Windows-1254'te karşılığı olmayan bayt; dizi = art arda 5 harf baytı.
const TANIMSIZ_1254 = new Set([0x81, 0x8D, 0x8E, 0x8F, 0x90, 0x9D, 0x9E]);
function yuksekBaytlar(b) {
  const n = Math.min(b.length, 262144); let yuksek = 0, dizide = 0, diziSay = 0, tanimsiz = false, ardisik = 0, uzun = false;
  for (let i = 0; i < n; i++) {
    const c = b[i];
    if (c < 0x80) { ardisik = 0; continue; }
    yuksek++;
    if (TANIMSIZ_1254.has(c)) tanimsiz = true;
    if (c >= 0xC0) { if (++ardisik >= 5) uzun = true; } else ardisik = 0;
  }
  for (let i = 0; i < n; i++) {
    const c = b[i], k = c >= 0xC2 && c <= 0xDF ? 1 : c >= 0xE0 && c <= 0xEF ? 2 : c >= 0xF0 && c <= 0xF4 ? 3 : 0;
    if (!k || i + k >= n) continue;
    let tamam = true;
    for (let j = 1; j <= k; j++) if (b[i + j] < 0x80 || b[i + j] > 0xBF) { tamam = false; break; }
    if (tamam) { diziSay++; dizide += k + 1; i += k; }
  }
  return { utf8: diziSay >= 2 && dizide * 4 >= yuksek * 3, tanimsiz, uzun };
}

/**
 * Windows-1254 diye okunan dosyada başka kod sayfası izi: 'tanimsiz-bayt' (1254'te karşılığı olmayan bayt: DOS Türkçe 857,
 * Japonca), 'baska-kod-sayfasi' (art arda 5 harf baytı: Kiril, Yunan, Arap) ya da null. UTF-8 ve UTF-16 dosyada null.
 * metinCoz bunu söylemez (dönüşü değişmedi); tabloOku `kodlama-supheli` uyarısı olarak verir.
 */
function kodlamaSuphesi(baytlar) {
  const b = baytlar instanceof Uint8Array ? baytlar : new Uint8Array(baytlar);
  let kodlama; try { kodlama = metinCoz(b).kodlama; } catch { return null; }
  if (kodlama !== 'windows-1254') return null;
  const y = yuksekBaytlar(b);
  return y.tanimsiz ? 'tanimsiz-bayt' : y.uzun ? 'baska-kod-sayfasi' : null;
}

/* ------------------------------------------------------------------ CSV ayrıştırma ve ayraç */

/**
 * RFC 4180: tırnak yalnız hücre başında açılır ('12" boru' düz metindir), "" kaçıştır, tırnak içinde satır sonu olur.
 * Satır sonu \r\n, \n ya da \r. Boş satır [''] döner (Excel satır numarası kaymasın). enCok: en çok kayıt (ayraç seçimi).
 */
function csvAyristir(metin, ayrac, enCok = Infinity) { return csvCoz(metin, ayrac, enCok).satirlar; }

// csvAyristir'ın çekirdeği: {satirlar, acik}. acik: dosya sonuna kadar kapanmayan tırnak varsa {satir, dosyaSatiri}
// (satir: kayıt numarası = Excel satırı; dosyaSatiri: tırnağın açıldığı fiziksel satır, metin düzenleyicideki numara).
function csvCoz(metin, ayrac, enCok = Infinity) {
  const satirlar = []; let satir = [], hucre = '', tirnak = false, i = 0, basla = 0, no = 1, acildi = 0;
  const n = metin.length;
  while (i < n && satirlar.length < enCok) {
    const c = metin[i];
    if (tirnak) {
      if (c === '"') { if (metin[i + 1] === '"') { hucre += '"'; i += 2; continue; } tirnak = false; i++; continue; }
      if (c === '\r' || (c === '\n' && metin[i - 1] !== '\r')) no++;
      hucre += c; i++; continue;
    }
    if (c === '"' && i === basla) { tirnak = true; acildi = no; i++; continue; }
    if (c === ayrac) { satir.push(hucre); hucre = ''; i++; basla = i; continue; }
    if (c === '\r' || c === '\n') {
      satir.push(hucre); satirlar.push(satir); satir = []; hucre = ''; no++;
      i += c === '\r' && metin[i + 1] === '\n' ? 2 : 1; basla = i; continue;
    }
    hucre += c; i++;
  }
  let acik = null;
  if (satirlar.length < enCok && (satir.length || basla < n)) {
    satir.push(hucre); satirlar.push(satir);
    if (tirnak) acik = { satir: satirlar.length, dosyaSatiri: acildi };
  }
  return { satirlar, acik };
}

const ADAYLAR = [';', '\t', ',', '|'];   // eşitlikte öncelik: Türkçe Excel ';', Excel'den yapıştırma sekme

/**
 * Ayracı bütün tablodan bir kez seçer (satır satır değil) ve nasıl seçtiğini söyler:
 * {ayrac, kesin, diger?, ust, alt, adaylar: [{ayrac, genislik, uyan, govde, ust, alt}]}. Aday ayraçlar tırnak dışında sayılır.
 * - İlk satır "sep=;" ise (Excel'in ayraç bildirimi) o ayraç kullanılır.
 * - Her aday için ilk 100 kayıtta en sık sütun sayısı (genislik, en az 2) bulunur. Bu genişliğe uyan ilk satırdan önceki en çok
 *   10 satır (rapor adı, tarih, boş satır) ve dosya 100 kayıttan kısaysa uyan son satırdan sonraki en çok 5 satır (dip not)
 *   oylamaya katılmaz: ust, alt (ikisi birlikte gövdenin yarısını geçerse hiçbiri dışlanmaz). Kalan gövdede genişliğe
 *   uyan satır sayısı uyan, gövde govde.
 * - Bölünen satırların hepsi bölünmeden tek sayı olarak okunuyorsa aday elenir: tek sütunda "1,5" ondalıktır. "2024,2025"
 *   (iki yıl) ve "1,2,3" sayı değil, sütundur.
 * - Virgül elenir: ';' ya da sekme bütün satırları aynı sayıda sütuna bölüyorsa ("1,5<sekme>2,5" iki sütundur) ya da başka bir
 *   aday gövdesinin yarısından çoğunu aynı genişliğe bölüyor ve o okumada virgül taşıyan hücrelerin hepsi sayıysa ("14.122,03":
 *   virgül ondalıktır; başlık satırına bakılmaz).
 * - Puan: uyan x (genislik - 1) x uyan / govde (uyan satırlardaki ayraç sayısı, tutarlılıkla çarpılı). Eşitlikte dışlanan
 *   satırı az olan, sonra ; sekme , | önceliği. Uyan aday yoksa ';'.
 * - kesin false: başka bir adayın puanı seçilenin en az yarısı (diger). Çağıran seçimi kullanıcıya gösterir.
 */
const SEP = /^\uFEFF?sep=([^\r\n"])(?=\r|\n|$)/i;
const YIL_CIFTI = /^(19|20)\d\d,(19|20)\d\d$/;
const ORNEK_KAYIT = 100, UST_SINIR = 10, ALT_SINIR = 5;
function ayracOlc(metin, a) {
  if (!metin.includes(a)) return null;
  const kayit = csvAyristir(metin, a, ORNEK_KAYIT), dolu = kayit.filter(r => r.some(h => !bosMu(h)));
  if (!dolu.length) return null;
  const gen = dolu.map(r => { let k = r.length; while (k > 0 && bosMu(r[k - 1])) k--; return k; });
  const say = new Map(); gen.forEach(g => say.set(g, (say.get(g) || 0) + 1));
  let mod = 0, modSay = 0;
  for (const [g, s] of say) if (s > modSay || (s === modSay && g > mod)) { mod = g; modSay = s; }
  if (mod < 2) return null;
  const bolunen = dolu.filter(r => r.length > 1).map(r => r.join(a));
  if (!YIL_CIFTI.test(kirp(bolunen[0])) && bolunen.every(s => sayiCoz(s).durum !== 'gecersiz')) return null;
  const ilk = gen.indexOf(mod), kalan = gen.length - 1 - gen.lastIndexOf(mod);
  let ust = ilk <= UST_SINIR ? ilk : 0, alt = kayit.length < ORNEK_KAYIT && kalan <= ALT_SINIR ? kalan : 0;
  if ((ust + alt) * 2 > gen.length - ust - alt) ust = alt = 0;   // "birkaç satır": gövdenin yarısından çoğu dışlanmaz
  return { ayrac: a, genislik: mod, uyan: modSay, govde: gen.length - ust - alt, ust, alt, tam: modSay === gen.length, dolu };
}
// Adayın puanı: uyan satırlardaki ayraç sayısı x tutarlılık = uyan x (genislik - 1) x uyan / govde. Geniş ve tutarlı tablo
// rastlantı olamaz; her satırında bir virgül bulunan metin sütunu (2 sütun) 5 sütunlu tabloyu geçemez. Tam sayılarla
// karşılaştırılır (iki eş aynı sonucu versin): x, y'den iyi mi; eşitlikte dışlanan satırı az olan, sonra ADAYLAR sırası.
const ayracPuan = (x, y) => x.uyan * x.uyan * (Math.min(x.genislik, 50) - 1) * y.govde - y.uyan * y.uyan * (Math.min(y.genislik, 50) - 1) * x.govde;
const ayracIyi = (x, y) => { const p = ayracPuan(x, y); return p ? p > 0 : x.ust + x.alt < y.ust + y.alt; };
// o, en'e yakın mı: puanı en az yarısı (en bütün satırlarda tutarlıyken o değilse yakın sayılmaz)
const ayracYakin = (o, en) => !(en.tam && !o.tam) &&
  2 * o.uyan * o.uyan * (Math.min(o.genislik, 50) - 1) * en.govde >= en.uyan * en.uyan * (Math.min(en.genislik, 50) - 1) * o.govde;
function ayracSec(metin) {
  const bildirim = SEP.exec(metin); if (bildirim) return { ayrac: bildirim[1], kesin: true, ust: 0, alt: 0, adaylar: [] };
  let olcum = ADAYLAR.map(a => ayracOlc(metin, a)).filter(Boolean);
  const virgul = olcum.find(o => o.ayrac === ',');
  if (virgul) {
    let once = null; for (const o of olcum) if ((o.ayrac === ';' || o.ayrac === '\t') && (!once || ayracIyi(o, once))) once = o;
    const ondalik = o => {
      if (o.uyan * 2 <= o.govde) return false;
      const h = o.dolu.slice(o.ust + 1, o.dolu.length - o.alt).flat().filter(x => x.includes(','));
      return h.length > 0 && h.every(x => sayiCoz(x).durum !== 'gecersiz');
    };
    if ((once && once.tam) || olcum.some(o => o !== virgul && ondalik(o))) olcum = olcum.filter(o => o !== virgul);
  }
  let en = null; for (const o of olcum) if (!en || ayracIyi(o, en)) en = o;
  if (!en) return { ayrac: ';', kesin: true, ust: 0, alt: 0, adaylar: [] };
  let diger = null;
  for (const o of olcum) {
    if (o === en || !ayracYakin(o, en)) continue;
    if (!diger || ayracIyi(o, diger)) diger = o;
  }
  const yalin = ({ ayrac, genislik, uyan, govde, ust, alt }) => ({ ayrac, genislik, uyan, govde, ust, alt });
  const sonuc = { ayrac: en.ayrac, kesin: !diger, ust: en.ust, alt: en.alt, adaylar: [en, ...olcum.filter(o => o !== en)].map(yalin) };
  if (diger) sonuc.diger = diger.ayrac;
  return sonuc;
}
function ayracBul(metin) { return ayracSec(metin).ayrac; }

/**
 * Metin → {satirlar, ayrac}: başlık seçmeden bütün satırlar, hücreler olduğu gibi (kendi başlık kuralı olan projeler için).
 * "sep=;" bildirim satırı boş satır [''] olur; Excel satır numarası kaymaz.
 * Bazı veritabanı dökümleri ayracı ters bölüyle kaçırır ("Tanzania\\, United Republic of"); yalnız satır genişliklerini
 * düzeltiyorsa öyle okunur ("C:\\Rapor\\" ile biten hücre bozulmasın).
 */
const KACIS = '\uE000';   // özel kullanım alanı: metinde geçmez, geçiyorsa kaçış denenmez
function ayir(metin, a) {
  let { satirlar, acik } = csvCoz(metin, a), kacis = 0;
  if (metin.includes('\\' + a) && !metin.includes(KACIS)) {
    const cesit = R => new Set(R.filter(r => r.length > 1).map(r => r.length)).size;
    const parca = metin.split('\\' + a), diger = csvCoz(parca.join(KACIS), a);
    if (cesit(diger.satirlar) < cesit(satirlar)) { satirlar = diger.satirlar.map(r => r.map(h => h.split(KACIS).join(a))); acik = diger.acik; kacis = parca.length - 1; }
  }
  if (SEP.test(metin)) satirlar[0] = [''];
  return { satirlar, acik, kacis };
}
function satirlaraAyir(metin, ayrac = null) {
  metin = metin.replace(/^\uFEFF/, '');
  const a = ayrac || ayracBul(metin);
  return { satirlar: ayir(metin, a).satirlar, ayrac: a };
}

/**
 * satirlaraAyir'ın sessiz kalmayan hali: {satirlar, ayrac, uyarilar}. Dosya sonuna kadar kapanmayan tırnakta
 * IceAktarmaHatasi('kapanmayan-tirnak', {satir, dosyaSatiri}) verir (tırnak içindeki satır sonu ve ayraç geçerlidir).
 * uyarilar: {kod: 'ayrac-belirsiz', ayrac, diger, adaylar} (ayracSec kesin değil), {kod: 'ters-bolu-kacis', sayi} (ters bölüyle
 * kaçırılmış ayraç hücre içi sayıldı). Başlığı kendi kuralıyla bulan proje bunu, ardından alanSayisiDenetle'yi kullanır.
 */
function satirlariOku(metin, secenekler = {}) {
  metin = metin.replace(/^\uFEFF/, '');
  const uyarilar = []; let a = secenekler.ayrac;
  if (!a) { const s = ayracSec(metin); a = s.ayrac; if (!s.kesin) uyarilar.push({ kod: 'ayrac-belirsiz', ayrac: a, diger: s.diger, adaylar: s.adaylar }); }
  const { satirlar, acik, kacis } = ayir(metin, a);
  if (acik) throw new IceAktarmaHatasi('kapanmayan-tirnak', acik);
  if (kacis) uyarilar.push({ kod: 'ters-bolu-kacis', sayi: kacis });
  return { satirlar, ayrac: a, uyarilar };
}

/**
 * Alan sayısı denetimi (ortak kural K4): başlıkla tutmayan satır kaydırılmaz, atlanır ve hücreleriyle döner.
 * satirlar: ham satırlar; baslikIndeksi: başlığın 0 tabanlı indeksi (üstündeki satırlara bakılmaz).
 * → {genislik, atlananlar: [{satir, neden: 'alan-fazla' | 'alan-eksik', alan, beklenen, hucreler}], uyari}; satir 1 tabanlı.
 * uyari: null ya da {kod: 'alan-sayisi', sayi, fazla, eksik, ilk, beklenen, veri}.
 * - Beklenen genişlik başlığın son dolu hücresine kadardır. Başlığın sonunda boş hücre varsa ("Ad;Soyad;"), veri satırlarının
 *   yarısından çoğunda da o alan varsa ve en az birinde doluysa adsız sütun sayılır (tabloOku "Sütun C" der).
 * - Fazla: son dolu hücresi beklenenin ötesinde. Eksik: alan sayısı beklenenden az. Sondaki boş hücreler ("Ali;Kaya;;") sayılmaz.
 * - Veri satırlarının yarısından çoğu fazla (ya da eksik) alanlıysa sorun satırlarda değil başlıkta ya da ayraçtadır:
 *   IceAktarmaHatasi('baslik-uyusmuyor', {beklenen, bulunan, sayi, veri, yon}).
 */
function alanSayisiDenetle(satirlar, baslikIndeksi = 0) {
  const son = r => { let k = r.length; while (k > 0 && bosMu(r[k - 1])) k--; return k; };
  const bas = satirlar[baslikIndeksi] || [], B = son(bas), H = bas.length, veri = [];
  for (let i = baslikIndeksi + 1; i < satirlar.length; i++) { const w = son(satirlar[i]); if (w) veri.push([i, w, satirlar[i].length]); }
  let G = B;
  for (let g = H; g > B; g--) if (veri.filter(v => v[2] >= g).length * 2 > veri.length && veri.some(v => v[1] >= g && v[1] <= H)) { G = g; break; }
  const atlananlar = []; let fazla = 0, eksik = 0;
  for (const [i, w, n] of veri) {
    if (w > G) { fazla++; atlananlar.push({ satir: i + 1, neden: 'alan-fazla', alan: w, beklenen: G, hucreler: satirlar[i] }); }
    else if (n < G) { eksik++; atlananlar.push({ satir: i + 1, neden: 'alan-eksik', alan: n, beklenen: G, hucreler: satirlar[i] }); }
  }
  for (const [yon, k] of [['fazla', fazla], ['eksik', eksik]]) {
    if (k * 2 <= veri.length) continue;
    const say = new Map(); let bulunan = 0, enCok = 0;
    for (const x of atlananlar) if (x.neden === 'alan-' + yon) say.set(x.alan, (say.get(x.alan) || 0) + 1);
    for (const [g, s] of say) if (s > enCok || (s === enCok && g > bulunan)) { bulunan = g; enCok = s; }
    throw new IceAktarmaHatasi('baslik-uyusmuyor', { beklenen: G, bulunan, sayi: k, veri: veri.length, yon });
  }
  const uyari = atlananlar.length ? { kod: 'alan-sayisi', sayi: atlananlar.length, fazla, eksik, ilk: atlananlar[0].satir, beklenen: G, veri: veri.length } : null;
  return { genislik: G, atlananlar, uyari };
}

/* ------------------------------------------------------------------ (b) Başlıklar */

/** "Sipariş No." → "siparis_no", "EMAIL" → "email", "ID" → "id", "İl" → "il", BOM'lu "Ad" → "ad". */
function baslikAnahtari(b) {
  return String(b ?? '').replace(/\uFEFF/g, '').replace(/[İI]/g, 'i').replace(/ı/g, 'i').toLowerCase()
    .replace(/ğ/g, 'g').replace(/ü/g, 'u').replace(/ş/g, 's').replace(/ö/g, 'o').replace(/ç/g, 'c')
    .normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '');
}

/**
 * Başlıkları alanlara eşler. alanlar: {alan: [eş ad, …]} (alanın kendi adı da eş sayılır). Önce tam eşleşme, sonra
 * "eş_" ile başlayan ("Tutar (TL)" → tutar). Her sütun bir alana gider. → {eslesme: {alan: sütun indeksi}, eksik, eslenmeyenler}
 */
function basliklariEsle(basliklar, alanlar) {
  const anahtar = basliklar.map(baslikAnahtari), eslesme = {}, kullanildi = new Set();
  for (const onek of [false, true]) {
    for (const [alan, esler] of Object.entries(alanlar)) {
      if (alan in eslesme) continue;
      for (const es of [alan, ...esler].map(baslikAnahtari).filter(Boolean)) {
        const i = anahtar.findIndex((k, j) => !kullanildi.has(j) && (k === es || (onek && k.startsWith(es + '_'))));
        if (i >= 0) { eslesme[alan] = i; kullanildi.add(i); break; }
      }
    }
  }
  const sirali = {}; for (const alan of Object.keys(alanlar)) if (alan in eslesme) sirali[alan] = eslesme[alan];
  return { eslesme: sirali, eksik: Object.keys(alanlar).filter(a => !(a in eslesme)), eslenmeyenler: basliklar.filter((_, j) => !kullanildi.has(j)) };
}

/**
 * Başlık satırının indeksi (0 tabanlı; yoksa -1). alanlar verilirse ilk 20 satırda en çok alan eşleyen satır. Yoksa dolu
 * hücre sayısı en genişin en az %60'ı olan ve hücrelerinin hepsi sayı olmayan ilk satır (üstteki rapor adı atlanır).
 */
function baslikSatiriBul(satirlar, alanlar = null) {
  const bak = satirlar.slice(0, 20), dolu = r => r.filter(h => !bosMu(h));
  if (alanlar) {
    let enIyi = -1, enCok = 0;
    bak.forEach((r, i) => { const k = Object.keys(basliklariEsle(r.map(kirp), alanlar).eslesme).length; if (k > enCok) { enCok = k; enIyi = i; } });
    if (enIyi >= 0) return enIyi;
  }
  const enGenis = Math.max(0, ...bak.map(r => dolu(r).length));
  if (!enGenis) return -1;
  for (let i = 0; i < bak.length; i++) {
    const d = dolu(bak[i]);
    if (d.length && d.length * 5 >= enGenis * 3 && d.some(h => sayiCoz(h).durum === 'gecersiz')) return i;
  }
  return bak.findIndex(r => dolu(r).length > 0);
}

/** Satır veri gibi mi görünüyor: dolu hücrelerinin hepsi sayı ya da tarih (başlık olamaz). Boş satırda false. */
const TARIH = /^[0-9]{1,4}[./-][0-9]{1,2}[./-][0-9]{1,4}([ T][0-9]{1,2}:[0-9]{2}(:[0-9]{2})?)?$/;
function veriSatiriMi(hucreler) {
  const dolu = hucreler.map(h => kirp(String(h ?? ''))).filter(h => h !== '');
  return dolu.length > 0 && dolu.every(h => TARIH.test(h) || sayiCoz(h).durum !== 'gecersiz');
}

/* ------------------------------------------------------------------ (c) Sayılar */

const PARA = /^(₺|TL|TRY|\$|€|USD|EUR)|(₺|TL|TRY|\$|€|USD|EUR)$/gi;
const sayiDegeri = (t, eksi) => { const n = Number(t); if (!Number.isFinite(n)) return null; const d = eksi ? -n : n; return d === 0 ? 0 : d; };

/**
 * Metinden sayı, nasıl okunduğuyla: {deger, durum, adaylar?, yuzde?}. durum: 'sayi' | 'bos' | 'gecersiz' | 'belirsiz'.
 * dil: 'tr' (1.234,5), 'en' (1,234.5) ya da null (bilinmiyor). Kural: yazım tek okumaya izin veriyorsa okunur
 * ("1.234.567", "1.234,5", "1,5", "0,500"); tek ayraç ve ardından tam 3 rakam iki türlü okunabilir ("1.500", "1,500"):
 * ayraç dilin binlik ayracıysa binlik okunur (tr "1.500" = 1500, en "1,500" = 1500), değilse ya da dil bilinmiyorsa
 * 'belirsiz' döner, adaylar: [ondalık okuma, binlik okuma]. Tahmin edilmez; proje kullanıcıya sorar ya da satırı reddeder.
 * ₺/TL/$/€ atılır; "%15" ve "15%" 15 döner, yuzde: true. "(1.234)" eksidir. inf, NaN, 1e400 geçersizdir.
 */
function sayiCoz(v, dil = null) {
  if (typeof v === 'boolean') return { deger: null, durum: 'gecersiz' };
  if (typeof v === 'number') return Number.isFinite(v) ? { deger: v === 0 ? 0 : v, durum: 'sayi' } : { deger: null, durum: 'gecersiz' };
  if (v == null) return { deger: null, durum: 'bos' };
  let s = kirp(String(v));
  if (!s) return { deger: null, durum: 'bos' };
  const gecersiz = { deger: null, durum: 'gecersiz' };
  let eksi = false, yuzde = false;
  if (s.length > 2 && s[0] === '(' && s[s.length - 1] === ')') { eksi = true; s = s.slice(1, -1); }
  s = s.replace(/[ \u00a0\u2009\u202f]/g, '').replace(PARA, '');
  if (s.startsWith('%')) { yuzde = true; s = s.slice(1); } else if (s.endsWith('%')) { yuzde = true; s = s.slice(0, -1); }
  if (s[0] === '-' || s[0] === '+') { if (s[0] === '-') { if (eksi) return gecersiz; eksi = true; } s = s.slice(1); }
  s = s.replace(PARA, '');
  const ek = yuzde ? { yuzde: true } : {};
  const sonuc = t => { const d = sayiDegeri(t, eksi); return d === null ? gecersiz : { deger: d, durum: 'sayi', ...ek }; };
  if (/^\d+(\.\d+)?[eE][-+]?\d+$/.test(s)) return sonuc(s);
  if (!/^(\d[\d.,]*\d|\d|[.,]\d+)$/.test(s)) return gecersiz;
  const nokta = s.split('.').length - 1, virgul = s.split(',').length - 1;
  if (!nokta && !virgul) return sonuc(s);
  if (nokta && virgul) {
    const ond = s.lastIndexOf('.') > s.lastIndexOf(',') ? '.' : ',', bin = ond === '.' ? ',' : '.';
    if ((ond === '.' ? nokta : virgul) !== 1) return gecersiz;
    const [tam, kesir] = s.split(ond);
    if (!new RegExp(`^\\d{1,3}(\\${bin}\\d{3})+$`).test(tam)) return gecersiz;
    return sonuc(tam.split(bin).join('') + '.' + kesir);
  }
  const c = nokta ? '.' : ',', k = nokta || virgul;
  if (k > 1) return new RegExp(`^\\d{1,3}(\\${c}\\d{3})+$`).test(s) ? sonuc(s.split(c).join('')) : gecersiz;
  const [a, b] = s.split(c);
  if (!(b.length === 3 && a.length >= 1 && a.length <= 3 && a[0] !== '0')) return sonuc((a || '0') + '.' + b);
  if (dil && c === (dil === 'tr' ? '.' : dil === 'en' ? ',' : null)) return sonuc(a + b);
  const ondalik = sayiDegeri(a + '.' + b, eksi), binlik = sayiDegeri(a + b, eksi);
  return { deger: null, durum: 'belirsiz', adaylar: [ondalik, binlik], ...ek };
}

/** Kısa yol: sayı ya da null (boş, geçersiz ve belirsiz null). Belirsizi kullanıcıya göstermek için sayiCoz kullan. */
function sayiOku(v, dil = null) { const r = sayiCoz(v, dil); return r.durum === 'sayi' ? r.deger : null; }

/**
 * Bir sütunun bütün değerleri: sayiCoz sonuçları; belirsiz hücre aynı sütundaki tek okunuşlu hücrelerin kanıtıyla çözülür
 * (Türkçe Excel CSV'sinde "1,125" yanında "2,5" varsa virgül ondalıktır → 1.125). Çözülen sonuçta sutundan: true olur
 * (nasıl okunduğu söylenir). Kanıt yoksa ya da çelişiyorsa (virgül hem ondalık hem binlik) belirsiz kalır.
 */
function sutunuCoz(degerler, dil = null) {
  const sonuclar = degerler.map(v => sayiCoz(v, dil)), rol = { '.': new Set(), ',': new Set() };
  degerler.forEach((v, i) => {
    if (sonuclar[i].durum !== 'sayi' || typeof v !== 'string') return;
    const t = v.replace(/[^\d.,]/g, ''), n = (t.match(/\./g) || []).length, v2 = (t.match(/,/g) || []).length;
    if (n && v2) { const o = t.lastIndexOf('.') > t.lastIndexOf(',') ? '.' : ','; rol[o].add('ondalik'); rol[o === '.' ? ',' : '.'].add('binlik'); }
    else if (n + v2 > 1) rol[n ? '.' : ','].add('binlik');
    else if (n + v2 === 1) { const c = n ? '.' : ',', [a, b] = t.split(c); if (!(b.length === 3 && a.length >= 1 && a.length <= 3 && a[0] !== '0')) rol[c].add('ondalik'); }
  });
  return sonuclar.map((r, i) => {
    if (r.durum !== 'belirsiz') return r;
    const k = rol[String(degerler[i]).includes(',') ? ',' : '.'];
    if (k.size !== 1) return r;
    const { adaylar, durum, ...ek } = r;
    return { ...ek, deger: adaylar[k.has('ondalik') ? 0 : 1], durum: 'sayi', sutundan: true };
  });
}

/* ------------------------------------------------------------------ (e) Örnek satır */

/** Şablonun örnek satırı mı: bir hücre tam "ÖRNEK", "ÖRNEK-1", "sample_2" ya da ilk dolu hücre "Örnek …" ile başlıyor. */
function ornekSatirMi(hucreler) {
  const anahtar = hucreler.map(h => baslikAnahtari(h));
  if (anahtar.some(k => /^(ornek|sample)(_?\d+)?$/.test(k))) return true;
  const ilk = anahtar.find(k => k !== '');
  return ilk !== undefined && /^(ornek|sample)(_?\d+)?_/.test(ilk);
}

/* ------------------------------------------------------------------ (i) Dışa aktarma */

const TEHLIKELI = /^[=+\-@\t\r]/;
const SAYI_METNI = /^[-+]?\d[\d.,]*$/;
const korunurMu = s => TEHLIKELI.test(s) && !SAYI_METNI.test(s);

/**
 * Tek CSV hücresi. Formül sayılacak metin (= + - @ sekme, CR ile başlayan; "-5" gibi sayı metni hariç) önüne ' alır
 * (OWASP CSV injection). Sayı dilin ondalık ayracıyla yazılır (tr: 1,5). Ayraç, tırnak ya da satır sonu varsa tırnaklanır.
 */
function csvHucre(v, { ayrac = ';', dil = 'tr' } = {}) {
  let s;
  if (v == null) s = '';
  else if (typeof v === 'boolean') s = dil === 'tr' ? (v ? 'evet' : 'hayır') : (v ? 'yes' : 'no');
  else if (typeof v === 'number') s = !Number.isFinite(v) ? '' : dil === 'tr' ? String(v).replace('.', ',') : String(v);
  else { s = String(v); if (korunurMu(s)) s = "'" + s; }
  return s.includes(ayrac) || /["\r\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}

/** Satırlar (ilk satır başlık) → BOM'lu, CRLF'li CSV metni (Excel Türkçe harfleri doğru açar). */
function csvYaz(satirlar, { ayrac = ';', dil = 'tr', bom = true } = {}) {
  return (bom ? '\uFEFF' : '') + satirlar.map(r => r.map(h => csvHucre(h, { ayrac, dil })).join(ayrac)).join('\r\n') + '\r\n';
}

/** Okurken csvHucre'nin koyduğu korumayı geri alır: "'=A1" → "=A1"; "'abc" ve "'-5" olduğu gibi kalır. */
const korumaAl = s => (s[0] === "'" && korunurMu(s.slice(1)) ? s.slice(1) : null);

/* ------------------------------------------------------------------ Bütün tablo */

const sutunHarfi = i => (i >= 26 ? sutunHarfi(Math.floor(i / 26) - 1) : '') + String.fromCharCode(65 + (i % 26));
const kodNoktasi = s => [...s].length;

/**
 * Uyarının Türkçe varsayılan metni (proje kendi diline çevirebilir: kod ve sayılar uyarının içinde). Arayüz bunu gösterir.
 */
function uyariMetni(u) {
  const ad = a => (a === '\t' ? 'sekme' : `"${a}"`);
  switch (u.kod) {
    case 'ayrac-belirsiz': return `Ayraç ${ad(u.ayrac)} seçildi, ama dosya ${ad(u.diger)} ile de tutarlı bölünüyor; sütunlar yanlışsa ayracı elle seçin.`;
    case 'alan-sayisi': return `${u.sayi} satırın alan sayısı başlıkla tutmuyor (başlıkta ${u.beklenen} alan; ${u.fazla} satırda fazla, ${u.eksik} satırda eksik); ilk örnek: satır ${u.ilk}. Bu satırlar alınmadı: toplamlar eksik olabilir.`;
    case 'baslik-yok-gibi': return `Başlık yok gibi görünüyor: ${u.satir}. satırın bütün hücreleri sayı ya da tarih. Sütunlar numaralandı, bu satır veri olarak alındı.`;
    case 'kodlama-supheli': return 'Dosyanın karakter kodlaması tanınmadı (UTF-8, UTF-16 ya da Windows-1254 gibi durmuyor); harfler bozuk görünebilir. Dosyayı UTF-8 olarak kaydedip yeniden yükleyin.';
    case 'ters-bolu-kacis': return `${u.sayi} yerde ters bölüyle yazılmış ayraç hücrenin içinde sayıldı.`;
    case 'cok-satirli-hucre': return `${u.sayi} hücre birden çok satıra yayılıyor ve içinde ayraç var (ilk örnek: satır ${u.ilk}); yanlış yerdeki bir tırnak satırları yutmuş olabilir, satır sayısını kaynağınızla karşılaştırın.`;
    default: return u.kod;
  }
}

/**
 * Dosya baytlarını (Uint8Array/ArrayBuffer) ya da yapıştırılan metni tabloya çevirir. Hücreler metin kalır.
 * secenekler: ayrac, alanlar ({alan: [eş ad]}), baslikSatiri (Excel satır no), enCokSatir, enCokBayt, enUzunHucre,
 *   ornekDenetimi (true), bosBaslik ('Sütun {harf}').
 * → {basliklar, anahtarlar, satirlar: [{satir, hucreler, kayit?}], atlananlar: [{satir, neden, sutun?, alan?, beklenen?, hucreler?}],
 *    uyarilar: [{kod, …}], ozet: {veri, okunan, atlanan}, kodlama, ayrac, baslikSatiri, eslesme?, eksik?, eslenmeyenler?}.
 *    satir: Excel'deki satır numarası (1 tabanlı). okunan + atlanan = veri (her zaman). baslikSatiri 0: başlık yok.
 * Alan sayısı başlıkla tutmayan satır kaydırılmaz: atlananlar'a hücreleriyle girer ('alan-fazla', 'alan-eksik') ve uyarilar'da
 * 'alan-sayisi' çıkar. Hatalar: kapanmayan-tirnak {satir, dosyaSatiri}, baslik-uyusmuyor {beklenen, bulunan, sayi, veri, yon}.
 */
function tabloOku(girdi, secenekler = {}) {
  const { alanlar = null, enCokSatir = SINIRLAR.satir, enCokBayt = SINIRLAR.bayt, enUzunHucre = SINIRLAR.hucre,
    ornekDenetimi = true, bosBaslik = 'Sütun {harf}' } = secenekler;
  let metin, kodlama; const uyarilar = [];
  if (typeof girdi === 'string') {
    if (girdi.length > enCokBayt) throw new IceAktarmaHatasi('bayt-siniri', { sinir: enCokBayt, bulunan: girdi.length });
    if (girdi.includes('\0')) throw new IceAktarmaHatasi('metin-degil');
    metin = girdi.replace(/^\uFEFF/, ''); kodlama = 'metin';
  } else {
    const uzunluk = girdi.byteLength ?? girdi.length;
    if (uzunluk > enCokBayt) throw new IceAktarmaHatasi('bayt-siniri', { sinir: enCokBayt, bulunan: uzunluk });
    ({ metin, kodlama } = metinCoz(girdi));
    const suphe = kodlama === 'windows-1254' ? kodlamaSuphesi(girdi) : null;
    if (suphe) uyarilar.push({ kod: 'kodlama-supheli', neden: suphe });
  }
  if (bosMu(metin)) throw new IceAktarmaHatasi('bos');
  const oku = satirlariOku(metin, { ayrac: secenekler.ayrac }), ham = oku.satirlar, ayrac = oku.ayrac;
  uyarilar.push(...oku.uyarilar);
  let bi, basliksiz = false;
  if (secenekler.baslikSatiri) { bi = secenekler.baslikSatiri - 1; if (bi >= ham.length) throw new IceAktarmaHatasi('baslik-yok'); }
  else {
    bi = baslikSatiriBul(ham, alanlar);
    if (bi < 0) throw new IceAktarmaHatasi('bos');
    // Bütün hücreleri sayı ya da tarih olan satır başlık yapılmaz (alan eşleyen satır başlıktır)
    basliksiz = veriSatiriMi(ham[bi]) && !(alanlar && Object.keys(basliklariEsle(ham[bi].map(kirp), alanlar).eslesme).length);
  }
  // Hücre: korumayı al (korumalıysa olduğu gibi), değilse kenar boşluğunu kırp
  const temiz = r => r.map(h => korumaAl(h) ?? kirp(h));
  const bas = basliksiz ? [] : temiz(ham[bi]), ilkVeri = basliksiz ? bi : bi + 1;
  const govde = ham.slice(ilkVeri).map(temiz);
  while (govde.length && govde[govde.length - 1].every(h => h === '')) govde.pop();   // dosya sonundaki boş satırlar
  if (govde.length > enCokSatir) throw new IceAktarmaHatasi('satir-siniri', { sinir: enCokSatir, bulunan: govde.length });
  // Başlıksız tabloda ölçü ilk veri satırıdır
  const denetim = alanSayisiDenetle([basliksiz ? govde[0] : bas, ...govde], 0), genislik = denetim.genislik;
  const tutmayan = new Map(denetim.atlananlar.map(a => [a.satir - 2, a]));   // gövde indeksi → kayıt
  const goruldu = new Map();
  const basliklar = Array.from({ length: genislik }, (_, i) => {
    const t = bas[i] || bosBaslik.replace('{harf}', sutunHarfi(i)), n = (goruldu.get(t) || 0) + 1;
    goruldu.set(t, n); return n > 1 ? `${t} (${n})` : t;
  });
  const sonuc = { basliklar, anahtarlar: basliklar.map(baslikAnahtari), satirlar: [], atlananlar: [], kodlama, ayrac, baslikSatiri: basliksiz ? 0 : bi + 1 };
  let esle = null;
  if (alanlar) { esle = basliklariEsle(basliklar, alanlar); Object.assign(sonuc, esle); }
  if (basliksiz) uyarilar.push({ kod: 'baslik-yok-gibi', satir: bi + 1 });
  if (denetim.uyari) uyarilar.push({ ...denetim.uyari, ilk: denetim.uyari.ilk - 2 + ilkVeri + 1 });
  let cokSatirli = 0, cokIlk = 0;
  govde.forEach((r, j) => {
    const satir = ilkVeri + 1 + j, hucreler = Array.from({ length: genislik }, (_, i) => r[i] ?? '');
    if (r.every(h => h === '')) return sonuc.atlananlar.push({ satir, neden: 'bos-satir' });
    const t = tutmayan.get(j);
    if (t) return sonuc.atlananlar.push({ satir, neden: t.neden, alan: t.alan, beklenen: t.beklenen, hucreler: r });
    const uzun = hucreler.findIndex(h => h.length > enUzunHucre && kodNoktasi(h) > enUzunHucre);
    if (uzun >= 0) return sonuc.atlananlar.push({ satir, neden: 'uzun-hucre', sutun: basliklar[uzun] });
    if (ornekDenetimi && ornekSatirMi(hucreler)) return sonuc.atlananlar.push({ satir, neden: 'ornek' });
    // Çok satırlı hücrede bir satır dolusu ayraç: yanlış yerdeki tırnak çifti satır yutmuş olabilir (alan sayısı tutsa da)
    if (genislik >= 3) for (const h of hucreler) if (/[\r\n]/.test(h) && h.split(ayrac).length >= genislik) { if (!cokSatirli++) cokIlk = satir; }
    const kayit = esle ? Object.fromEntries(Object.entries(esle.eslesme).map(([a, i]) => [a, hucreler[i]])) : null;
    sonuc.satirlar.push(kayit ? { satir, hucreler, kayit } : { satir, hucreler });
  });
  if (cokSatirli) uyarilar.push({ kod: 'cok-satirli-hucre', sayi: cokSatirli, ilk: cokIlk });
  sonuc.uyarilar = uyarilar;
  sonuc.ozet = { veri: govde.length, okunan: sonuc.satirlar.length, atlanan: sonuc.atlananlar.length };
  return sonuc;
}

const api = { SURUM, SINIRLAR, HATA_METINLERI, IceAktarmaHatasi, metinCoz, kodlamaSuphesi, csvAyristir, ayracSec, ayracBul, satirlaraAyir, satirlariOku, alanSayisiDenetle, baslikAnahtari, basliklariEsle, baslikSatiriBul, veriSatiriMi, sayiCoz, sayiOku, sutunuCoz, ornekSatirMi, csvHucre, csvYaz, uyariMetni, tabloOku };
kok.IceAktarma = api;
if (typeof module === 'object' && module.exports) module.exports = api;
})(globalThis);
