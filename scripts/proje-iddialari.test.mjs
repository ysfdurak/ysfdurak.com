// Sitedeki proje sayıları projenin kendi deposundan (19 Aralık 2026, kullanıcı kararı "Sentetik: iddia = kod").
// Neden: Sentetik Veri Atölyesi kartı İK için "6 tablo" diyordu, uygulama 7 üretiyordu; sayı sitede elle yazılıydı.
// Akış: sayının kaynağı projedir. Projenin kendi testi README'deki sayıyı koddan denetler (Sentetik: tests/iddia.test.mjs);
// bu test de README'deki o satırı okuyup sitedeki kartla karşılaştırır. Proje sayısı değişince önce README (projenin CI'ı
// kırmızı olur), sonra site (bu test kırmızı olur) güncellenir.
//
// README CI'da GitHub'dan (main) okunur; yerelde PROJE_KLASORU=/home/claude verilirse klasördeki çalışma kopyasından.
// README'de beklenen satır yoksa (proje tarafı henüz birleşmemiş) o iddia karşılaştırılmaz ve test çıktısında adıyla yazar;
// satır var ama sayı tutmuyorsa kırmızıdır.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const SITE = readFileSync('src/data/projects.ts', 'utf8');
const SAYI = { altı: 6, six: 6, beş: 5, five: 5, yedi: 7, seven: 7, sekiz: 8, eight: 8 };

export const KAYNAKLAR = [
  {
    proje: 'sentetik-veri-atolyesi',
    dosya: 'README.md',
    oku: {
      eticaret: /\*\*Tablo sayısı:\*\* e-ticaret (\d+),/,
      depo: /\*\*Tablo sayısı:\*\*[^\n]*?depo operasyonu (\d+),/,
      ik: /\*\*Tablo sayısı:\*\*[^\n]*?İK (\d+);/,
      hata: /\*\*Kirli sürüm ve cevap anahtarı:\*\* (\d+) hata türü/,
      diyalekt: /SQL for (\w+) dialects/,
    },
    site: [
      [['eticaret', 'depo', 'ik'], (v) => `e-ticaret (${v.eticaret} tablo), depo operasyonu (${v.depo} tablo) ve İK (${v.ik} tablo)`],
      [['eticaret', 'depo', 'ik'], (v) => `e-commerce (${v.eticaret} tables), warehouse operations (${v.depo} tables) and HR (${v.ik} tables)`],
      [['hata'], (v) => `Kirli sürüm: ${v.hata} hata türü`],
      [['hata'], (v) => `Dirty version: ${v.hata} error types`],
      [['diyalekt'], (v) => `'SQL (${v.diyalekt} diyalekt)'`],
    ],
  },
];

async function oku(proje, dosya) {
  if (process.env.PROJE_KLASORU) return readFileSync(`${process.env.PROJE_KLASORU}/${proje}/${dosya}`, 'utf8');
  // GitHub ara sıra 5xx döner; tek aksama "iddia yanlış" sayılmasın. 404 gerçek yokluktur, yeniden denenmez.
  let r;
  for (let i = 0; i < 4; i++) {
    if (i) await new Promise(t => setTimeout(t, 1500 * i));
    r = await fetch(`https://raw.githubusercontent.com/ysfdurak/${proje}/main/${dosya}`).catch(() => ({ ok: false, status: 'ağ hatası' }));
    if (r.ok || r.status === 404) break;
  }
  assert.ok(r.ok, `${proje}/${dosya} okunamadı: HTTP ${r.status}`);
  return r.text();
}

export function degerler(metin, desenler) {
  const v = {}, eksik = [];
  for (const [ad, d] of Object.entries(desenler)) {
    const m = metin.match(d);
    if (!m) { eksik.push(ad); continue; }
    v[ad] = /^\d+$/.test(m[1]) ? Number(m[1]) : SAYI[m[1].toLowerCase()] ?? m[1];
  }
  return { v, eksik };
}

for (const k of KAYNAKLAR) {
  test(`${k.proje}: sitedeki sayılar projenin ${k.dosya} dosyasıyla aynı`, async (t) => {
    const { v, eksik } = degerler(await oku(k.proje, k.dosya), k.oku);
    const atlanan = [];
    for (const [alanlar, metin] of k.site) {
      if (alanlar.some((a) => eksik.includes(a))) { atlanan.push(alanlar.join('/')); continue; }
      assert.ok(SITE.includes(metin(v)), `src/data/projects.ts şunu yazmalı: ${metin(v)}`);
    }
    if (atlanan.length === k.site.length) return t.skip(`${k.dosya}'de iddia satırları yok`);
    if (atlanan.length) t.diagnostic(`${k.dosya}'de henüz yok, karşılaştırılmadı: ${[...new Set(atlanan)].join(', ')}`);
  });
}
