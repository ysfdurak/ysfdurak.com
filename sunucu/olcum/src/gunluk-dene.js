// Sabah özetini şimdi gösterir, --gonder ile telefona da yollar (o günün sabah gönderimini etkilemez).
// Sunucuda: sudo docker exec olcum node src/gunluk-dene.js [--gonder]
import { readFile } from 'node:fs/promises';
import pg from 'pg';
import { disOkuyucu } from './dis.js';
import { haberci } from './haber.js';
import { gunlukVeri, ozetMetni } from './gunluk.js';

const db = new pg.Pool({ connectionString: process.env.DATABASE_URL, max: 1 });
const projeler = JSON.parse(await readFile(new URL('../projeler.json', import.meta.url), 'utf8'));
const metin = ozetMetni(await gunlukVeri(db, projeler, disOkuyucu(process.env)), projeler);
console.log(metin);
if (process.argv.includes('--gonder')) {
  const n = await haberci(process.env).haberVer(metin, { tikla: 'https://olcum.ysfdurak.com/yonetim?gun=7' });
  console.log(n ? `\nGönderildi (${n} kanal).` : '\nGÖNDERİLEMEDİ: KURULUM_HABER_URL boş ya da kanal hata verdi.');
  if (!n) process.exitCode = 1;
}
await db.end();
