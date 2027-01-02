// Yayındaki proje sürümleri: günlük iş (site-sayilari.yml) siteyi yeniden derletmek gerekip gerekmediğini buradan anlar.
import { SURUMLER } from '../data/surumler.mjs';

export const GET = () => new Response(JSON.stringify(SURUMLER), { headers: { 'content-type': 'application/json' } });
