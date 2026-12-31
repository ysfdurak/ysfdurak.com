<!-- bolum: Arayüz -->
### Nabız: ortak şifreyle girişte çıkış düğmesi yok (tekrar)
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=on-kontrol · uygulanir=vps
**Nerede:** `web/app.js` › `cikisDugmesi`, `kisiSec` (kurum girişi, `GIRIS=site`)
**Ne oldu:** Ortak site şifresiyle kurum alanına giren kişi ekrandan çıkamıyor ve deneme alanına dönemiyor. Sunucuda `/v1/cikis` var, ama düğme yalnız kişi girişinde (`GIRIS=kisi`) gösteriliyor.
**Kök neden:** 18 Aralık'taki "çıkış yok" düzeltmesi yalnız kişi girişi için yapıldı; düğme `oturumKisi` dolu olmasına bağlandı, ortak girişte bu alan boş.
**Nasıl yakalandı:** Kör test senaryosu hazırlanırken üç uygulama yerelde birlikte çalıştırıldı, kurum girişinden sonra ekranda çıkış arandı.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Giriş yolu birden çoksa çıkış her yol için ayrı ayrı denenir.
**Koruma:** yok: düzeltmeyle birlikte `tests/tarayici/giris_test.py`'ye ortak girişte çıkış adımı eklenecek.
**Türdeş:** Öteki projelerde henüz aranmadı; düzeltmeyle birlikte ortak girişi olan projelerde aranacak.
**Anahtar:** Nabız, kurum girişi, ortak şifre, GIRIS=site, çıkış, oturum
