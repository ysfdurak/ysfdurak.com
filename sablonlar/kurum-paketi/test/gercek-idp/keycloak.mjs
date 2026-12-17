// Gerçek Keycloak'a (kurumların en sık kendi kurduğu açık kaynak kimlik sağlayıcı) karşı uçtan uca giriş.
// oidc-provider testinin (dogrula.mjs) yanında: Keycloak'ın gerçek giriş formu, PKCE zorunluluğu (S256), istemci sırrıyla
// token alma ve grup eşleyicisinden gelen "groups" alanı denenir. CI'da Keycloak Docker'da realm içe aktarılarak açılır:
//   docker run -d -p 8081:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin \
//     -v $PWD/test/gercek-idp/keycloak:/opt/keycloak/data/import quay.io/keycloak/keycloak:26.0 start-dev --import-realm
//   KEYCLOAK=http://127.0.0.1:8081 node test/gercek-idp/keycloak.mjs
import assert from 'node:assert/strict';
import { oidcOlustur, rolBul } from '../../node/oidc.js';

const kok = process.env.KEYCLOAK || 'http://127.0.0.1:8081';
const issuer = `${kok}/realms/firma`;
const donusUrl = 'http://127.0.0.1:39999/api/giris/oidc/donus';
const cerez = new Map();
async function git(url, secenek = {}) {
  const r = await fetch(url, { ...secenek, redirect: 'manual', headers: { ...(secenek.headers || {}), cookie: [...cerez].map(([k, v]) => `${k}=${v}`).join('; ') } });
  for (const c of r.headers.getSetCookie()) { const [kv] = c.split(';'); const i = kv.indexOf('='); cerez.set(kv.slice(0, i), kv.slice(i + 1)); }
  return r;
}
// Önce sayısal varlıklar, en son &amp; çözülür; tersi "&amp;#61;" gibi metni iki kez çözer (CodeQL js/double-escaping).
const cozHtml = (s) => s.replace(/&#x3d;|&#61;/gi, '=').replace(/&amp;/g, '&');

try {
  const o = oidcOlustur({ issuer, istemci: 'kalkan', sir: 'cok-gizli-istemci-sirri-0123456789', donusUrl, kapsam: 'openid email profile' });
  const yetki = await o.baslat();
  assert.match(yetki, /code_challenge_method=S256/, 'PKCE gönderilmeli');
  let r = await git(yetki);
  assert.equal(r.status, 200, `giriş formu beklenirken HTTP ${r.status}`);
  const form = await r.text();
  const eylem = /<form[^>]+id="kc-form-login"[^>]+action="([^"]+)"/.exec(form)?.[1];
  assert.ok(eylem, 'Keycloak giriş formu bulunamadı');
  r = await git(cozHtml(eylem), {
    method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ username: 'ayse', password: 'Deneme-Parola-2026', credentialId: '' }).toString(),
  });
  const yer = r.headers.get('location');
  assert.ok(yer?.startsWith(donusUrl), `dönüş adresine yönlenmedi (HTTP ${r.status}, ${yer})`);
  const k = await o.tamamla(Object.fromEntries(new URL(yer).searchParams), new URL(yetki).searchParams.get('state'));
  assert.equal(k.eposta, 'ayse@firma.test');
  assert.equal(k.ad, 'Ayşe Koç');
  assert.equal(rolBul(k.gruplar, [['ISG-Uzman', 'uzman'], ['Herkes', 'calisan']]), 'uzman');
  // Aynı state ikinci kez kullanılamaz (yeniden oynatma)
  await assert.rejects(() => o.tamamla(Object.fromEntries(new URL(yer).searchParams), new URL(yetki).searchParams.get('state')));
  console.log('keycloak: tamam', { eposta: k.eposta, gruplar: k.gruplar });
} catch (e) {
  console.error('keycloak: HATA', e);
  process.exitCode = 1;
}
