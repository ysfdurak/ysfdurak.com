// Portföy otomasyon denetiminin saf kuralları (scripts/portfoy-otomasyon.mjs kullanır, .test.mjs dener).
//
// Neden (19 Aralık 2026): aynı gün üç "elle kalmış iş" bulundu (yapılacaklar listesi, MCP kayıt defteri, kurum kiti
// sürümleri). MCP kaydı Termin ve Pusula'da otomatiğe bağlanmış, Emanet atlanmıştı: düzeltme bir depoda yapılıyor,
// türdeşleri unutuluyordu. Bu denetim her gün bütün depolarda aynı kuralları arar; yeni depo da kendiliğinden girer.

// İş akışı metninin "on:" bloğundaki tetikler (yalnız üst düzey anahtarlar).
export function tetikler(yaml) {
  const satirlar = yaml.split('\n');
  const i = satirlar.findIndex((s) => /^on:\s*$/.test(s) || /^on:\s*\S/.test(s));
  if (i < 0) return [];
  const tek = satirlar[i].match(/^on:\s*(\S.*)$/);
  if (tek) {
    // Akış biçimi ({ a: {}, b: { … } }) ya da tek ad / liste: yalnız birinci düzeydeki anahtarlar alınır.
    const govde = tek[1].trim();
    if (!govde.startsWith('{')) return [...govde.matchAll(/[a-z_]+/g)].map((m) => m[0]);
    const out = [];
    let derinlik = 0;
    for (let k = 0; k < govde.length; k++) {
      const c = govde[k];
      if (c === '{' || c === '[') derinlik++;
      else if (c === '}' || c === ']') derinlik--;
      else if (derinlik === 1 && /[a-z_]/.test(c) && !/[a-z_]/.test(govde[k - 1] || '')) {
        const m = govde.slice(k).match(/^([a-z_]+)\s*:/);
        if (m) { out.push(m[1]); k += m[1].length - 1; }
      }
    }
    return out;
  }
  const out = [];
  for (let j = i + 1; j < satirlar.length && (/^\s/.test(satirlar[j]) || !satirlar[j].trim()); j++) {
    const m = satirlar[j].match(/^ {2}([a-z_]+):/);
    if (m) out.push(m[1]);
  }
  return out;
}

// Yayın iş akışı (kurulum kiti, kurum paketi, sürüm paketi, MCP kaydı) yalnız elle çalışıyorsa bulgudur.
export const YAYIN_AKISLARI = /^(kurulum-kiti|kurum-paketi|surum|mcp-kayit)\.ya?ml$/;
export function elleKalanYayin(dosya, yaml) {
  if (!YAYIN_AKISLARI.test(dosya)) return null;
  const t = tetikler(yaml);
  if (t.length && t.every((x) => x === 'workflow_dispatch')) return `${dosya} yalnız elle çalışıyor (sürüm artınca ya da takvimle kendiliğinden çalışmalı)`;
  return null;
}

// server.json varsa MCP kayıt iş akışı olmalı ve server.json değişince çalışmalı.
export function mcpKaydi(dosyalar, mcpYaml) {
  if (!dosyalar.includes('server.json')) return null;
  if (mcpYaml == null) return 'server.json var ama .github/workflows/mcp-kayit.yml yok (resmî MCP kayıt defterine kendiliğinden gitmez)';
  if (!/paths:\s*\[[^\]]*server\.json/.test(mcpYaml) && !/-\s*server\.json/.test(mcpYaml)) return 'mcp-kayit.yml server.json değişince çalışmıyor';
  return null;
}

// Proje dokümanı: standart ad docs/PROJE.md (karar 19 Aralık 2026). Eskime: dokümanın son güncellemesinden sonra
// koda dokunan değişiklik var ve ya 10+ commit birikti ya da 14+ gün geçti. Belge, test ve iş akışı dosyaları kod sayılmaz.
export const KOD_DEGIL = /(^docs\/|\.md$|^\.github\/|(^|\/)tests?\/|\.test\.|_test\.|^LICENSE|^NOTICE|\.json$)/;
export function dokumanDurumu({ dosyalar, dokumanTarihi, kodDegisen, commitSayisi, simdi = Date.now() }) {
  const ad = dosyalar.includes('docs/PROJE.md') ? 'docs/PROJE.md' : dosyalar.find((f) => /^docs\/PROJE[_-]?REHBERI\.md$/i.test(f));
  if (!ad) return { seviye: 'yok', not: 'proje dokümanı yok (docs/PROJE.md)' };
  const notlar = [];
  if (ad !== 'docs/PROJE.md') notlar.push(`adı standart değil: ${ad} → docs/PROJE.md`);
  const gun = dokumanTarihi ? Math.floor((simdi - new Date(dokumanTarihi).getTime()) / 864e5) : null;
  if (kodDegisen > 0 && (commitSayisi >= 10 || (gun ?? 0) >= 14)) notlar.push(`eski: son güncellemeden bu yana ${commitSayisi} commit, ${kodDegisen} kod dosyası değişti (${gun} gün)`);
  return { seviye: notlar.some((n) => n.startsWith('eski')) ? 'eski' : notlar.length ? 'ad' : 'tamam', ad, not: notlar.join('; ') };
}

// Hâkimiyet kitapçığı, proje dokümanından 7 günden fazla geride kalırsa eskidir.
export function kitapcikDurumu(kitapcikTarihi, dokumanTarihi) {
  if (!kitapcikTarihi) return 'kitapçık yok';
  if (dokumanTarihi && new Date(dokumanTarihi) - new Date(kitapcikTarihi) > 7 * 864e5) return 'kitapçık proje dokümanının gerisinde';
  return null;
}

// Bekleyen PR: açılışından bu yana gün sayısı eşiği geçenler.
export function bekleyenler(prler, esikGun = 3, simdi = Date.now()) {
  return prler.filter((p) => !p.taslak && (simdi - new Date(p.acildi).getTime()) / 864e5 >= esikGun)
    .sort((a, b) => a.acildi.localeCompare(b.acildi));
}

// Sitedeki durum bilgisi eskidi mi? (22 Aralık 2026: Yenilikler ve "Nasıl çalışıyorum" haftada iki kez eskidi, ikisinde de
// kullanıcı fark etti.) Üç kaynak elle yazılır: rota.json'daki tarama günü ve durum notu, guvence.ts'teki test günü.
const gunFarki = (iso, simdi) => Math.floor((simdi - new Date(`${iso}T00:00:00Z`).getTime()) / 864e5);
export function siteEskime({ sonTarama, testGunu, simdi = Date.now() }) {
  const n = [];
  if (!(gunFarki(sonTarama, simdi) <= 7)) n.push(`Yenilikler ve Rota: son tarama ${sonTarama}, 7 günden eski ("durumları güncelle" de)`);
  if (!(gunFarki(testGunu, simdi) <= 14)) n.push(`Nasıl çalışıyorum: test sayıları ${testGunu} tarihli, 14 günden eski (guvence.ts)`);
  return n;
}

// Rota notunda yazan sürüm, deponun DURUM.md'sindeki sürümün ana ya da ara numarasından geride mi? Yama farkı sayılmaz.
// Notta birden çok sürüm olabilir (tarayıcı + Windows): biri tutuyorsa yeter. Notta ya da DURUM.md'de sürüm yoksa bakılmaz.
export function rotaSurumFarki(not, durumMd) {
  const satir = (durumMd || '').split('\n').find((x) => /^\|\s*\*\*Sürüm\*\*/.test(x)) || '';
  const depo = satir.match(/\d+\.\d+(?:\.\d+)?/)?.[0];
  const notta = [...(not || '').matchAll(/(?<![\d.])(\d+\.\d+)\.\d+/g)].map((m) => m[1]);
  if (!depo || !notta.length) return null;
  const ara = depo.split('.').slice(0, 2).join('.');
  return notta.includes(ara) ? null : `Rota notunda ${notta.join(', ')} yazıyor, depo ${depo}`;
}
