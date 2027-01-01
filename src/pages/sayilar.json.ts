// Yayındaki proje sayıları: günlük iş (site-sayilari.yml) siteyi yeniden derletmek gerekip gerekmediğini buradan anlar.
import { PROJE_SAYILARI } from '../data/proje-sayilari.mjs';

export const GET = () => new Response(JSON.stringify(PROJE_SAYILARI), { headers: { 'content-type': 'application/json' } });
