// Ölçüm servisi: https://olcum.ysfdurak.com
// Ayarlar ortam değişkenlerinden okunur (.env.example). Kurulum: sunucu/kurulum-olcum.sh
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import pg from 'pg';
import { kur, temizle, dersAdlariniEkle } from './depo.js';
import { uygulamaOlustur } from './uygulama.js';
import { disOkuyucu } from './dis.js';
import { haberci } from './haber.js';
import { bekci } from './sentetik.js';
import { gunlukTuru } from './gunluk.js';

const ortam = process.env;
if (!ortam.DATABASE_URL) throw Error('DATABASE_URL tanımlı değil (.env).');
if (!ortam.YONETIM_SIFRE || ortam.YONETIM_SIFRE.length < 12) throw Error('YONETIM_SIFRE en az 12 karakter olmalı (.env).');

const db = new pg.Pool({ connectionString: ortam.DATABASE_URL, max: 5 });
const tuz = await kur(db);
const projeler = JSON.parse(await readFile(new URL('../projeler.json', import.meta.url), 'utf8'));
dersAdlariniEkle(projeler, JSON.parse(await readFile(new URL('../ders-adlari.json', import.meta.url), 'utf8')));
const surumler = JSON.parse(await readFile(new URL('../surumler.json', import.meta.url), 'utf8'));
const haber = haberci(ortam);
const saklamaGun = Math.min(730, Math.max(7, Number(ortam.SAKLAMA_GUN) || 180));

const isle = uygulamaOlustur({
  db,
  tuz,
  projeler,
  kokenler: (ortam.IZINLI_KOKENLER || 'https://ysfdurak.com,https://*.ysfdurak.com').split(',').map((s) => s.trim()).filter(Boolean),
  adresDenetimi: ortam.ADRES_DENETIMI !== '0',
  yonetim: { kullanici: ortam.YONETIM_KULLANICI || 'yusuf', sifre: ortam.YONETIM_SIFRE },
  disOku: disOkuyucu(ortam),
  surumler,
  // Yeni kurulum, tarayıcı hatası ve geri bildirim gelince isteğe bağlı haber: ntfy ve/veya e-posta (src/haber.js).
  haberVer: haber.haberVer,
  // Kendi geri bildirimini tutan uygulama (Pusula) iç ağdan bu anahtarla haber ister.
  icAnahtar: (ayar) => ortam[ayar?.dis?.anahtar] || '',
  // Ölçüm sağlığı testi (.github/workflows/olcum-saglik.yml); boşsa uç kapalı.
  sentetikAnahtar: ortam.OLCUM_SENTETIK_ANAHTARI || '',
});

// Saklama süresi dolan olay ve geri bildirimler günde iki kez silinir.
const temizlik = () => temizle(db, saklamaGun).catch((e) => console.error('Temizlik hatası:', e.message));
temizlik();
setInterval(temizlik, 12 * 3600e3).unref();

// Bekçi: 26 saattir ölçüm testi gelmiyorsa (iş akışı durdu ya da ölçüm koptu) günde bir kez haber (src/sentetik.js).
let bekciHaberi = 0;
const bekciTuru = () => bekci(db, haber.haberVer, bekciHaberi).then((t) => { bekciHaberi = t; }).catch((e) => console.error('Bekçi hatası:', e.message));
setInterval(bekciTuru, 3600e3).unref();

// Sabah özeti: dünün sayıları 08:00 TR'den sonraki ilk turda telefona (src/gunluk.js). GUNLUK_OZET=0 kapatır.
if (ortam.GUNLUK_OZET !== '0' && haber.kanallar.length) {
  const disOku = disOkuyucu(ortam);
  const ozetTuru = () => gunlukTuru(db, projeler, { haberVer: haber.haberVer, disOku }).catch((e) => console.error('Sabah özeti hatası:', e.message));
  ozetTuru();
  setInterval(ozetTuru, 5 * 60e3).unref();
}

const port = Number(ortam.PORT) || 8080;
createServer(isle).listen(port, () => console.log(`Ölçüm servisi çalışıyor: :${port} · saklama ${saklamaGun} gün · ${Object.keys(projeler).filter((k) => !k.startsWith('_')).length} proje · haber kanalı: ${haber.kanallar.join(', ') || 'kapalı'}`));

for (const s of ['SIGTERM', 'SIGINT']) process.on(s, () => db.end().finally(() => process.exit(0)));
