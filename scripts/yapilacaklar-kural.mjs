// docs/YAPILACAKLAR.md eşitlemesinin saf kuralları (scripts/yapilacaklar-esitle.mjs kullanır, .test.mjs dener).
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

export const ozet = (madde) => madde.split('\n')[0].replace(/<!--[\s\S]*?-->/g, '').replace(/[<>]/g, '').replace(/^\s*- /, '').replace(/\*\*/g, '').trim().slice(0, 120);

const AYLAR = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'];
const tarih = (iso) => { const d = new Date(iso); return `${d.getUTCDate()} ${AYLAR[d.getUTCMonth()]}`; };

// prler: [{ depo, no, baslik, url, acildi, yazar, taslak }] ; bakilamayan: depo adları
// Çıktı her gün aynı kalsın diye yaş ("3 gün") değil açılış tarihi yazılır: değişmeyen liste commit üretmez.
export function prBlogu(prler, bakilamayan = []) {
  const sirali = [...prler].sort((a, b) => a.acildi.localeCompare(b.acildi) || a.depo.localeCompare(b.depo) || a.no - b.no);
  const satir = (p) => `  - [${p.depo} #${p.no}](${p.url}) · ${p.baslik.replace(/[[\]]/g, '')} · ${tarih(p.acildi)}${p.taslak ? ' · taslak' : ''}`;
  const insan = sirali.filter((p) => !/dependabot/i.test(p.yazar));
  const bot = sirali.filter((p) => /dependabot/i.test(p.yazar));
  const out = [BLOK_BASI];
  if (!sirali.length) out.push('- **Açık PR yok.**');
  else {
    out.push(`- **Açık PR'lar (${sirali.length})**: birleştir ya da kapat. Eskiden yeniye; liste GitHub'dan kendiliğinden üretilir, elle yazma.`);
    out.push(...insan.map(satir));
    if (bot.length) { out.push('  - Dependabot (Claude önce bakabilir):'); out.push(...bot.map((p) => '  ' + satir(p))); }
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
