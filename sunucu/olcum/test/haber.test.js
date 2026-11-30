import { test } from 'node:test';
import assert from 'node:assert/strict';
import { haberci } from '../src/haber.js';

const HESAP = 'a'.repeat(32);
const sahte = (yanitlar) => { const cagri = []; return { cagri, getir: async (url, o) => { cagri.push({ url, o }); return yanitlar.shift() ?? { ok: true, status: 200, json: async () => ({ success: true }) }; } }; };
const sessiz = { error: () => {} };

test('değişken yoksa kanal yok; haberVer hiçbir şey göndermez', async () => {
  const s = sahte([]);
  const h = haberci({}, { getir: s.getir });
  assert.deepEqual(h.kanallar, []);
  await h.haberVer('x');
  assert.equal(s.cagri.length, 0);
});

test('e-posta: Cloudflare REST uç noktası, Bearer anahtar, kimden/kime', async () => {
  const s = sahte([]);
  const h = haberci({ CF_HESAP_ID: HESAP, CF_EPOSTA_ANAHTAR: 'gizli', KURULUM_EPOSTA_KIMDEN: 'bildirim@ysfdurak.com', KURULUM_EPOSTA_KIME: 'ben@ornek.com' }, { getir: s.getir });
  assert.deepEqual(h.kanallar, ['eposta']);
  await h.haberVer('Yeni kurulum: Acme · İvme 1.0.0');
  const [c] = s.cagri;
  assert.equal(c.url, `https://api.cloudflare.com/client/v4/accounts/${HESAP}/email/sending/send`);
  assert.equal(c.o.headers.Authorization, 'Bearer gizli');
  const g = JSON.parse(c.o.body);
  assert.equal(g.to, 'ben@ornek.com');
  assert.match(g.subject, /Acme/);
});

test('eksik ya da bozuk e-posta ayarı kanalı açmaz', () => {
  assert.deepEqual(haberci({ CF_HESAP_ID: 'kisa', CF_EPOSTA_ANAHTAR: 'g', KURULUM_EPOSTA_KIMDEN: 'a@b.co', KURULUM_EPOSTA_KIME: 'c@d.co' }).kanallar, []);
  assert.deepEqual(haberci({ CF_HESAP_ID: HESAP, CF_EPOSTA_ANAHTAR: 'g', KURULUM_EPOSTA_KIMDEN: 'a@b.co', KURULUM_EPOSTA_KIME: 'kötü\nBcc: x@y.z' }).kanallar, []);
});

test('bir kanal düşerse diğeri yine gider ve hata fırlatılmaz', async () => {
  const s = sahte([{ ok: false, status: 500, json: async () => ({}) }]);
  const h = haberci({ KURULUM_HABER_URL: 'https://ntfy.sh/konu', CF_HESAP_ID: HESAP, CF_EPOSTA_ANAHTAR: 'g', KURULUM_EPOSTA_KIMDEN: 'a@b.co', KURULUM_EPOSTA_KIME: 'c@d.co' }, { getir: s.getir, gunluk: sessiz });
  assert.deepEqual(h.kanallar, ['ntfy', 'eposta']);
  await h.haberVer('x');
  assert.equal(s.cagri.length, 2);
});
