# Proje sayıları siteye ve profile nasıl gider?

Sorun (1 Ocak 2027): Sorgu Haritası 109 kurala çıkmıştı; sitede 95, GitHub profilinde 49 yazıyordu. Haftalık denetim farkı
buluyordu ama düzeltme elle kalıyordu.

```
projenin kodu ──► sayilar.json ──► site (derlenirken okur) ──► ysfdurak.com
 (test: gerideyse kırmızı)     └─► GitHub profili (günlük iş)
```

1. **Projede:** `sayilar.json` koddan üretilir (Sorgu Haritası: `node tools/sayilar.mjs`). Kural eklenip dosya güncellenmezse projenin testi durur.
2. **Sitede:** `npm run build`, Astro'dan önce `scripts/proje-sayilari.mjs --derleme` çalıştırır; `src/data/proje-sayilari.mjs` güncellenir,
   `projects.ts` sayıyı oradan alır. Kaynağa ulaşılamazsa dosyadaki son bilinen sayı yayınlanır; derleme durmaz.
3. **Yeniden derleme:** Site her değişiklikte zaten derlenir. Değişiklik olmayan günler için `site-sayilari.yml` her sabah canlı
   `https://ysfdurak.com/sayilar.json` ile kaynağı karşılaştırır, gerideyse derleme adresini (gizli değer `SITE_DERLEME_ADRESI`) çağırır.
4. **Profilde:** `ysfdurak/ysfdurak` deposunun günlük işi `<!-- sayi:depo.alan -->…<!-- /sayi -->` arasını yazar.
5. **Depo açıklaması (About):** depo ayarıdır, iş akışı yazamaz. Günlük iş eskidiğini görürse kırmızı olur; Claude ya da Yusuf düzeltir.

**Emniyet:** Sayı düşerse ya da %20'den çok artarsa yayınlanmaz, günlük iş kırmızı olur. Doğruysa
`node scripts/proje-sayilari.mjs --yaz --onayla` çalıştırılıp PR açılır; profilde iş elle `onayla` seçilerek koşulur.

**Kapsam dışı:** ölçümler (yük, hız, geçen test sayısı) ölçüldüğü günle yazılır; görsel ve videolardaki sayılar yeniden çekim ister.

**Yeni proje ya da sayı eklemek:** projede `sayilar.json` + testi, `src/data/proje-sayilari.mjs`'e alan, `projects.ts`'te yer tutucu,
`araclar/portfoy/sayilar.json`'da o sayının eski satırı silinir. Yalnız herkese açık depolar okunur.
