import { zamanlanmis } from './saglik.js';

// Bu Worker iki iş yapar: (1) zamanlayıcıyla dış kesinti izleme (worker/saglik.js, 5 dakikada bir);
// (2) yalnız kök adres (/) için: ziyaretçiyi tarayıcı diline göre /tr/ ya da /en/'ye gönderir.
// Diğer bütün adresler doğrudan statik dosyalardan sunulur (wrangler.jsonc → assets.run_worker_first: ["/"]).
// Kural: Accept-Language'de Türkçe, İngilizceden önce (ya da tek başına) geliyorsa /tr/, başka her dilde /en/.
// Dil bilgisi yoksa (Googlebot gibi) /tr/: site varsayılan olarak Türkçedir.
export function dilSec(acceptLanguage) {
  if (!acceptLanguage) return 'tr';
  const diller = acceptLanguage
    .split(',')
    .map((parca, sira) => {
      const [etiket, ...ayar] = parca.trim().toLowerCase().split(';');
      const q = ayar.map((a) => a.trim()).find((a) => a.startsWith('q='));
      return { dil: etiket.split('-')[0], q: q ? Number(q.slice(2)) || 0 : 1, sira };
    })
    .filter((d) => d.dil && d.dil !== '*' && d.q > 0)
    .sort((a, b) => b.q - a.q || a.sira - b.sira);
  if (diller.length === 0) return 'tr';
  return diller[0].dil === 'tr' ? 'tr' : 'en';
}

export default {
  async scheduled(controller, env, ctx) {
    ctx.waitUntil(zamanlanmis(env));
  },
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== '/') return env.ASSETS.fetch(request);
    const dil = dilSec(request.headers.get('accept-language'));
    return new Response(null, {
      status: 302,
      headers: {
        Location: `/${dil}/${url.search}`,
        Vary: 'Accept-Language',
        'Cache-Control': 'private, no-store',
      },
    });
  },
};
