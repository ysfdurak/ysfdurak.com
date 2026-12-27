// Eşitlik testinin JS yarısı: node esitlik-kos.mjs <vakalar.json> [modül yolu] → her vaka için sonuç (JSON, stdout).
// Python yarısı test_ice_aktarma.py içinde aynı alanları aynı adlarla üretir; iki çıktı birebir karşılaştırılır.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const P = await import(process.argv[3] ? pathToFileURL(process.argv[3]).href : './ice-aktarma.mjs');
const vakalar = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const bayt = hex => Uint8Array.from(hex.match(/../g) || [], h => parseInt(h, 16));
const dene = f => { try { return f(); } catch (e) { return e instanceof P.IceAktarmaHatasi ? { hata: e.kod, ayrinti: e.ayrinti } : { cokme: String(e) }; } };
const sonuc = vakalar.map(v => {
  const girdi = 'hex' in v ? bayt(v.hex) : v.metin;
  const metin = dene(() => (typeof girdi === 'string' ? { metin: girdi, kodlama: 'metin' } : P.metinCoz(girdi)));
  const c = { no: v.no, kodlama: metin.kodlama ?? metin };
  c.tablo = dene(() => { const { baslikSatiri, ...t } = P.tabloOku(girdi, v.secenekler); return { ...t, baslik_satiri: baslikSatiri }; });
  if (typeof metin.metin === 'string') {
    c.ayir = dene(() => P.satirlaraAyir(metin.metin));
    if (P.ayracSec) c.sec = dene(() => P.ayracSec(metin.metin));
    if (P.uyariMetni && c.tablo.uyarilar) c.metinler = c.tablo.uyarilar.map(P.uyariMetni);
  }
  return c;
});
process.stdout.write(JSON.stringify(sonuc));
