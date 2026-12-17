// Sertifikalı bir OpenID sağlayıcıya (npm oidc-provider, OpenID Foundation sertifikalı) karşı uçtan uca deneme.
// Sahte sağlayıcı testinin kaçırabileceği uyumsuzlukları (istemci kimlik doğrulama biçimi, PKCE zorunluluğu,
// keşif belgesi, aud/azp, nonce) yakalar. CI'da: npm i --no-save oidc-provider@9 && node test/gercek-idp/dogrula.mjs
import assert from 'node:assert/strict';
import Provider from 'oidc-provider';
import { oidcOlustur, rolBul } from '../../node/oidc.js';

const PORT = 39_000 + Math.floor(Math.random() * 1000);
const issuer = `http://127.0.0.1:${PORT}`;
const donusUrl = 'http://127.0.0.1:39999/api/giris/oidc/donus';
const provider = new Provider(issuer, {
  clients: [{ client_id: 'kalkan', client_secret: 'cok-gizli-istemci-sirri-0123456789', redirect_uris: [donusUrl], grant_types: ['authorization_code'], response_types: ['code'] }],
  claims: { openid: ['sub'], email: ['email', 'email_verified'], profile: ['name'], groups: ['groups'] },
  scopes: ['openid', 'email', 'profile', 'groups'],
  async findAccount(_ctx, id) {
    return { accountId: id, claims: () => ({ sub: id, email: `${id}@firma.test`, email_verified: true, name: 'Ayşe Koç', groups: ['ISG-Uzman', 'Herkes'] }) };
  },
  conformIdTokenClaims: false, // istenen kapsamdaki alanlar id_token'a da konsun (Entra'daki groups gibi)
  features: { devInteractions: { enabled: true } },
});
const sunucu = provider.listen(PORT);

const cerez = new Map();
async function git(url, secenek = {}) {
  const r = await fetch(url, { ...secenek, redirect: 'manual', headers: { ...(secenek.headers || {}), cookie: [...cerez].map(([k, v]) => `${k}=${v}`).join('; ') } });
  for (const c of r.headers.getSetCookie()) { const [kv] = c.split(';'); const i = kv.indexOf('='); cerez.set(kv.slice(0, i), kv.slice(i + 1)); }
  return r;
}
const mutlak = (l) => new URL(l, issuer).toString();

try {
  const o = oidcOlustur({ issuer, istemci: 'kalkan', sir: 'cok-gizli-istemci-sirri-0123456789', donusUrl, kapsam: 'openid email profile groups' });
  const yetki = await o.baslat();
  let r = await git(yetki);
  // Giriş ve onay ekranları (oidc-provider'ın geliştirme etkileşimleri) → sonunda bizim dönüş adresimize yönlenir.
  for (let adim = 0; adim < 10; adim++) {
    const yer = r.headers.get('location');
    assert.ok(yer, `adım ${adim}: yönlendirme yok (HTTP ${r.status})`);
    if (yer.startsWith(donusUrl)) {
      const u = new URL(yer);
      const k = await o.tamamla(Object.fromEntries(u.searchParams), new URL(yetki).searchParams.get('state'));
      assert.equal(k.eposta, 'ayse@firma.test');
      assert.equal(k.ad, 'Ayşe Koç');
      assert.equal(rolBul(k.gruplar, [['ISG-Uzman', 'uzman'], ['Herkes', 'calisan']]), 'uzman');
      console.log('gercek-idp: tamam', { surum: (await import('oidc-provider/package.json', { with: { type: 'json' } })).default.version, eposta: k.eposta, gruplar: k.gruplar });
      process.exitCode = 0;
      break;
    }
    if (/\/interaction\/[^/]+$/.test(new URL(mutlak(yer)).pathname)) {
      const sayfa = await (await git(mutlak(yer))).text();
      const prompt = /name="prompt" value="(\w+)"/.exec(sayfa)?.[1] ?? (sayfa.includes('name="login"') ? 'login' : 'consent');
      const govde = new URLSearchParams(prompt === 'login' ? { prompt, login: 'ayse', password: 'x' } : { prompt });
      r = await git(mutlak(yer), { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: govde.toString() });
      if (r.status === 200) r = await git(mutlak(yer) + (prompt === 'consent' ? '/confirm' : '/login'), { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: govde.toString() });
    } else r = await git(mutlak(yer));
  }
  if (process.exitCode !== 0) throw new Error('akış dönüş adresine ulaşmadı');
} catch (e) {
  console.error('gercek-idp: HATA', e);
  process.exitCode = 1;
} finally { sunucu.close(); }
