// Haber kanalını dener: sudo docker exec olcum node src/haber-dene.js
// Kanal yoksa ya da gönderim başarısızsa hata koduyla çıkar (kurulum-olcum.sh sonucu ekrana yazar).
import { haberci } from './haber.js';

let hata = 0;
const haber = haberci(process.env, { gunluk: { error: (...m) => { hata++; console.error(...m); } } });
if (!haber.kanallar.length) {
  console.error('Haber kanalı kapalı: .env içinde KURULUM_HABER_URL (ntfy) ya da dört e-posta değişkeni dolu olmalı.');
  process.exit(1);
}
await haber.haberVer('Deneme: geri bildirim haberleri bu kanala gelecek');
if (hata) process.exit(1);
console.log(`Deneme haberi gönderildi: ${haber.kanallar.join(', ')}`);
