// Açık işler listesi (gizli depodaki YAPILACAKLAR.md) eşitlemesinin saf kuralları (scripts/yapilacaklar-esitle.mjs kullanır, .test.mjs dener).
//
// Neden (19 Aralık 2026): liste elle tutuluyordu; aynı gün paralel sohbetlerde birleşen dört PR ve açılan beş yeni PR
// listeye girmedi, kullanıcı "güncel değil" diyene kadar fark edilmedi. Elle tutulan listenin geride kalması o gün
// fark edilen üçüncü elle iş oldu. Artık:
//  1. PR listesi elle yazılmaz: iki işaret arasındaki blok her çalışmada GitHub'dan baştan üretilir.
//  2. Makinenin denetleyebileceği madde satır sonuna işaret alır; iş bitince madde kendiliğinden silinir:
//       <!-- oto: depo ysfdurak/otopano -->                       depo açılınca biter
//       <!-- oto: calisma ysfdurak/sorgu-haritasi surum.yml sonra=2026-12-01 -->   o tarihten sonra başarılı çalışma olunca biter
//       <!-- oto: pr ysfdurak/kalkan#46 -->                       PR kapanınca (birleşince ya da kapatılınca) biter
//     İşaretsiz madde elle kalır (sunucu, telefon, uzman işleri gibi makinenin göremediği işler).

export const BLOK_BASI = '<!-- oto:pr-listesi başla -->';
export const BLOK_SONU = '<!-- oto:pr-listesi bitti -->';
const ISARET = /<!--\s*oto:\s*(depo|calisma|pr)\s+([^>]*?)\s*-->/;

// "ysfdurak/kalkan#46" | "ysfdurak/otopano" | "ysfdurak/x dosya.yml sonra=2026-12-01"
export function isaretOku(satir) {
  const m = satir.match(ISARET);
  if (!m) return null;
  const [tur, govde] = [m[1], m[2].trim()];
  if (tur === 'pr') {
    const p = govde.match(/^([\w.-]+)\/([\w.-]+)#(\d+)$/);
    return p ? { tur, sahip: p[1], depo: p[2], no: Number(p[3]) } : { tur, hata: govde };
  }
  if (tur === 'depo') {
    const p = govde.match(/^([\w.-]+)\/([\w.-]+)$/);
    return p ? { tur, sahip: p[1], depo: p[2] } : { tur, hata: govde };
  }
  const p = govde.match(/^([\w.-]+)\/([\w.-]+)\s+([\w.-]+\.ya?ml)(?:\s+sonra=(\d{4}-\d{2}-\d{2}))?$/);
  return p ? { tur, sahip: p[1], depo: p[2], akis: p[3], sonra: p[4] || null } : { tur, hata: govde };
}

// Markdown'ı madde bloklarına böler: "- " ile başlayan satır ve altındaki girintili devam satırları bir maddedir.
export function maddeler(metin) {
  const satirlar = metin.split('\n');
  const sonuc = [];
  for (let i = 0; i < satirlar.length; i++) {
    const m = satirlar[i].match(/^(\s*)- /);
    if (!m) continue;
    let son = i;
    while (son + 1 < satirlar.length && satirlar[son + 1].trim() && satirlar[son + 1].match(/^(\s*)/)[1].length > m[1].length) son++;
    sonuc.push({ bas: i, son, metin: satirlar.slice(i, son + 1).join('\n'), isaret: isaretOku(satirlar[i]) });
    i = son;
  }
  return sonuc;
}

// Biten maddeleri çıkarır. bittiMi(isaret) → true | false | null (null: bakılamadı, madde kalır).
export async function bitenleriCikar(metin, bittiMi) {
  const satirlar = metin.split('\n');
  const silinen = [];
  const bakilamayan = [];
  for (const m of maddeler(metin).reverse()) {
    if (!m.isaret) continue;
    if (m.isaret.hata) { bakilamayan.push(`işaret okunamadı: ${m.isaret.hata}`); continue; }
    const s = await bittiMi(m.isaret);
    if (s === null) { bakilamayan.push(ozet(m.metin)); continue; }
    if (s) { satirlar.splice(m.bas, m.son - m.bas + 1); silinen.unshift(ozet(m.metin)); }
  }
  return { metin: bosBolumleriDoldur(satirlar.join('\n')), silinen, bakilamayan };
}

// Bütün maddeleri silinen alt başlığa (###) "Şu an açık iş yok." yazar; ## başlıkları düz metin taşıyabildiği için dokunulmaz.
function bosBolumleriDoldur(metin) {
  return metin.replace(/(^### [^\n]+\n)\n*(?=^#{2,3} |(?![\s\S]))/gm, '$1\nŞu an açık iş yok.\n\n');
}

export const ozet = (madde) => madde.split('\n')[0].split('<!--')[0].replace(/^\s*- /, '').replace(/\*\*/g, '').trim().slice(0, 120);

const AYLAR = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'];
const tarih = (iso) => { const d = new Date(iso); return `${d.getUTCDate()} ${AYLAR[d.getUTCMonth()]}`; };

// prler: [{ depo, no, baslik, url, acildi, yazar, taslak }] ; bakilamayan: depo adları
// Çıktı her gün aynı kalsın diye yaş ("3 gün") değil açılış tarihi yazılır: değişmeyen liste commit üretmez.
// Aynı iş birden çok depoya ayrı PR olarak düşer (21 Aralık 2026: "MCP parametre açıklamaları" 7 depoda 7 PR; liste
// 34 satıra çıktı, işler görünmez oldu). Gruplama anahtarı: aynı dal adı birden çok depoda varsa dal, yoksa sürüm
// öneki ("Sürüm 0.8.2: ") atılmış başlık. Kullanıcı grup adıyla toplu onay verir ("MCP açıklamalarını birleştir").
export const isAdi = (baslik) => baslik.replace(/^\s*(sürüm|surum|v)\s*[\d.]+\s*[:·-]\s*/i, '').replace(/\s*\(#\d+\)\s*$/, '').trim();
const DURUM_YAZI = { yesil: 'yeşil', kirmizi: 'kırmızı', bekliyor: 'test sürüyor' };

export function gruplar(prler) {
  const dalDepo = new Map();
  for (const p of prler) if (p.dal) dalDepo.set(p.dal, (dalDepo.get(p.dal) || new Set()).add(p.depo));
  const out = new Map();
  for (const p of prler) {
    const anahtar = p.dal && dalDepo.get(p.dal).size > 1 ? `dal:${p.dal}` : `is:${isAdi(p.baslik).toLocaleLowerCase('tr')}`;
    if (!out.has(anahtar)) out.set(anahtar, { ad: isAdi(p.baslik), prler: [] });
    out.get(anahtar).prler.push(p);
  }
  return [...out.values()].map((g) => ({ ...g, acildi: g.prler.map((p) => p.acildi).sort()[0] }))
    .sort((a, b) => a.acildi.localeCompare(b.acildi) || a.ad.localeCompare(b.ad));
}

// prler: [{ depo, no, baslik, url, acildi, yazar, taslak, dal?, durum? }] ; durum: yesil | kirmizi | bekliyor
export function prBlogu(prler, bakilamayan = []) {
  const ref = (p) => `[${p.depo} #${p.no}](${p.url})${p.durum === 'kirmizi' ? ' ❌' : ''}`;
  const ozetDurum = (ps) => {
    const say = (d) => ps.filter((p) => p.durum === d).length;
    return ['yesil', 'kirmizi', 'bekliyor'].filter(say).map((d) => `${say(d)} ${DURUM_YAZI[d]}`).join(', ');
  };
  const satir = (g) => {
    const ps = [...g.prler].sort((a, b) => a.depo.localeCompare(b.depo) || a.no - b.no);
    const d = ozetDurum(ps);
    const taslak = ps.some((p) => p.taslak) ? ' · taslak var' : '';
    if (ps.length === 1) return `  - ${ref(ps[0])} · ${ps[0].baslik.replace(/[[\]]/g, '')} · ${tarih(g.acildi)}${d ? ` · ${d}` : ''}${taslak}`;
    return `  - **${g.ad.replace(/[[\]*]/g, '')}** · ${ps.length} depo${d ? ` (${d})` : ''} · ${tarih(g.acildi)}${taslak}: ${ps.map(ref).join(', ')}`;
  };
  const insan = prler.filter((p) => !/dependabot/i.test(p.yazar));
  const bot = prler.filter((p) => /dependabot/i.test(p.yazar));
  const ig = gruplar(insan);
  const out = [BLOK_BASI];
  if (!prler.length) out.push('- **Açık PR yok.**');
  else {
    out.push(`- **Açık PR'lar (${prler.length} PR, ${ig.length + (bot.length ? 1 : 0)} iş)**: birleştir ya da kapat; grup adıyla toplu onay verilebilir. Eskiden yeniye; GitHub'dan kendiliğinden üretilir.`);
    out.push(...ig.map(satir));
    if (bot.length) {
      const b = [...bot].sort((x, y) => x.depo.localeCompare(y.depo) || x.no - y.no);
      const d = ozetDurum(b);
      out.push(`  - **Dependabot** · ${b.length} PR${d ? ` (${d})` : ''} (Claude önce bakabilir): ${b.map(ref).join(', ')}`);
    }
  }
  if (bakilamayan.length) out.push(`- Açık PR'larına bakılamayan depolar: ${[...bakilamayan].sort().join(', ')} (gizli depo ise IZLEME_TOKEN'a "Pull requests: Read" izni gerekir).`);
  out.push(BLOK_SONU);
  return out.join('\n');
}

export function blokYerlestir(metin, blok) {
  const a = metin.indexOf(BLOK_BASI);
  const b = metin.indexOf(BLOK_SONU);
  if (a < 0 || b < a) throw new Error(`YAPILACAKLAR.md'de ${BLOK_BASI} … ${BLOK_SONU} işaretleri yok`);
  return metin.slice(0, a) + blok + metin.slice(b + BLOK_SONU.length);
}

// İş günlüğüne ve iş özetine yazılan rapor. Eşitleme açık depoda koşar, günlüğü herkes okur; liste ise gizli depodadır
// (26 Aralık 2026: liste açık depodayken sunucu adımları, fatura durumu ve açık güvenlik işleri dışarıdan okunuyordu).
// Bu yüzden rapor madde metni taşımaz, yalnız sayı: silinen ve bakılamayan maddelerin adı canlı issue'da görünür.
export function raporMetni({ depo, pr, bakilamayanDepo = [], silinen = [], bakilamayan = [], degisti }) {
  return [
    `${depo} depo tarandı: ${pr} açık PR${bakilamayanDepo.length ? `, bakılamayan depo: ${bakilamayanDepo.length}` : ''}.`,
    ...(silinen.length ? [`✔ Biten ve listeden çıkan madde: ${silinen.length}`] : []),
    ...(bakilamayan.length ? [`? Bakılamayan, listede kalan madde: ${bakilamayan.length}`] : []),
    degisti ? 'Liste güncellendi.' : 'Liste zaten güncel.',
  ].join('\n');
}

// "Bekleyen PR" issue'su ne zaman kapanır? Bekleyen kalmadıysa kapanır; ama bakılamayan bir depo varsa o deponun bekleyen
// PR'ı görülemiyor olabilir. Eskiden "bakılamayan depo varsa hiç kapatma" deniyordu: PR'larına hiç bakılamayan üç gizli depo
// yüzünden bu koşul hep doğruydu ve issue (#447) 22 Aralık'tan 26 Aralık 2026'ya kadar bitmiş bir PR'la açık kaldı.
// Artık yalnız issue'da PR'ı yazan bir depoya bakılamıyorsa bekletilir.
export function bekleyenKapanir(bekleyenSayisi, issueGovdesi, bakilamayanDepo = [], sahip = 'ysfdurak') {
  if (bekleyenSayisi > 0) return false;
  return !bakilamayanDepo.some((d) => (issueGovdesi || '').includes(`github.com/${sahip}/${d}/pull/`));
}

// Bakılamayan depo da bekleyen iştir (28 Aralık 2026): eşitleme jetonu bir gizli depoyu okuyamıyordu (403), oradaki 4-5 günlük
// iki PR hiç uyarı vermedi; durum yalnız iş günlüğünde "bakılamayan depo: 3" diye yazıyordu. Issue gövdesine bölüm olarak girer,
// yeni bir depo okunamaz olunca yorum düşer. Düzeltme jetonun depo listesine eklemektir.
export function erisimBolumu(bakilamayanDepo = []) {
  if (!bakilamayanDepo.length) return '';
  return `\n### Bakılamayan depolar (${bakilamayanDepo.length})\nEşitleme jetonu bu depoların PR'larını okuyamıyor; buradaki bekleyen PR'lar uyarı vermez. `
    + `Jetonun (YAPILACAKLAR_JETON) depo erişimine ekle:\n${bakilamayanDepo.map((d) => `- \`${d}\``).join('\n')}\n`;
}

export function yeniErisimsiz(bakilamayanDepo = [], issueGovdesi = '') {
  return bakilamayanDepo.filter((d) => !(issueGovdesi || '').includes(`- \`${d}\``));
}

